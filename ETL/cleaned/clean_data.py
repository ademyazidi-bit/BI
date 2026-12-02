# ETL/cleaned/clean_data.py
from datetime import datetime, timezone
from pathlib import Path
import sys
import pandas as pd

sys.path.append(str(Path(__file__).resolve().parents[1]))
from config import SCHEMAS, ensure_schemas, get_engine, get_logger

logger = get_logger("ETL.cleaned")

MARITAL_MAP = {
    "Married": "Married",
    "Together": "Together",
    "Single": "Single",
    "Divorced": "Divorced",
    "Widow": "Widow",
    "Alone": "Single",
    "Absurd": "Other",
    "YOLO": "Other",
}

EDUCATION_MAP = {
    "Basic": "Basic",
    "Graduation": "Graduation",
    "Master": "Master",
    "2n Cycle": "Master",
    "PhD": "PhD",
}

NUMERIC_INT_COLS = [
    "ID",
    "Year_Birth",
    "Kidhome",
    "Teenhome",
    "Recency",
    "MntWines",
    "MntFruits",
    "MntMeatProducts",
    "MntFishProducts",
    "MntSweetProducts",
    "MntGoldProds",
    "NumDealsPurchases",
    "NumWebPurchases",
    "NumCatalogPurchases",
    "NumStorePurchases",
    "NumWebVisitsMonth",
    "AcceptedCmp1",
    "AcceptedCmp2",
    "AcceptedCmp3",
    "AcceptedCmp4",
    "AcceptedCmp5",
    "Complain",
    "Z_CostContact",
    "Z_Revenue",
    "Response",
]


def _resolve_promotion_code(row: pd.Series) -> str:
    """
    Détermine la promotion principale associée au client (alignée sur Dim_Promotion.PromotionCode).
    Si aucune campagne acceptée / valeur NULL -> 'NO_PROMOTION'.
    """
    campaign_priority = [
        ("AcceptedCmp5", "AcceptedCmp5"),
        ("AcceptedCmp4", "AcceptedCmp4"),
        ("AcceptedCmp3", "AcceptedCmp3"),
        ("AcceptedCmp2", "AcceptedCmp2"),
        ("AcceptedCmp1", "AcceptedCmp1"),
    ]
    for col, code in campaign_priority:
        if pd.notna(row.get(col)) and int(row[col]) == 1:
            return code
    return "NO_PROMOTION"


def run_clean_data() -> dict:
    engine = get_engine()
    ensure_schemas(engine)

    raw_table = f"{SCHEMAS['raw']}.marketing_campaign_raw"
    logger.info("Lecture de la table brute : %s", raw_table)
    df = pd.read_sql(f"SELECT * FROM {raw_table};", con=engine)

    rows_in = len(df)
    logger.info("[COMPTEUR ENTREE] Lignes lues depuis RAW : %d", rows_in)

    # 1. Suppression des doublons exacts puis sur ID
    exact_dups = int(df.duplicated().sum())
    if exact_dups > 0:
        df = df.drop_duplicates()

    df["ID"] = pd.to_numeric(df["ID"], errors="coerce")
    invalid_id_count = int(df["ID"].isna().sum())
    if invalid_id_count > 0:
        df = df.dropna(subset=["ID"])

    id_dups = int(df.duplicated(subset=["ID"]).sum())
    if id_dups > 0:
        df = df.drop_duplicates(subset=["ID"], keep="last")

    # 2. Nettoyage & typage des colonnes numériques
    for col in NUMERIC_INT_COLS:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0).astype(int)

    df["Income"] = pd.to_numeric(df["Income"], errors="coerce")

    # 3. Normalisation des chaînes de caractères (trim + mapping)
    for col in ["Education", "Marital_Status"]:
        df[col] = df[col].astype(str).str.strip()

    df["Education"] = df["Education"].map(EDUCATION_MAP).fillna("Other")
    df["Marital_Status"] = df["Marital_Status"].map(MARITAL_MAP).fillna("Other")

    # 4. Date Dt_Customer (DD-MM-YYYY -> DATE)
    df["Dt_Customer"] = pd.to_datetime(df["Dt_Customer"], dayfirst=True, errors="coerce").dt.date
    invalid_dates = int(df["Dt_Customer"].isna().sum())
    if invalid_dates > 0:
        logger.warning("Dates Dt_Customer invalides supprimées : %d", invalid_dates)
        df = df.dropna(subset=["Dt_Customer"])

    # 5. Traitement des NULL et outliers sur Income
    null_income_count = int(df["Income"].isna().sum())
    outlier_income_mask = df["Income"] > 200000
    outlier_income_count = int(outlier_income_mask.sum())

    valid_income_median = float(df.loc[df["Income"].notna() & (~outlier_income_mask), "Income"].median())
    df["is_income_imputed"] = df["Income"].isna() | outlier_income_mask
    df.loc[df["is_income_imputed"], "Income"] = valid_income_median

    # 6. Traitement des outliers sur Year_Birth (< 1940)
    outlier_birth_mask = df["Year_Birth"] < 1940
    outlier_birth_count = int(outlier_birth_mask.sum())
    valid_birth_median = int(df.loc[~outlier_birth_mask, "Year_Birth"].median())
    df["is_birth_imputed"] = outlier_birth_mask
    df.loc[outlier_birth_mask, "Year_Birth"] = valid_birth_median

    # 7. Gestion des promotions NULL / absentes -> 'NO_PROMOTION' (clé -1 'No Promotion')
    if "Promo_Code" not in df.columns:
        df["Promo_Code"] = df.apply(_resolve_promotion_code, axis=1)
    else:
        df["Promo_Code"] = df["Promo_Code"].fillna("NO_PROMOTION").replace({"": "NO_PROMOTION", "No Promotion": "NO_PROMOTION"})

    no_promo_count = int((df["Promo_Code"] == "NO_PROMOTION").sum())

    # 8. Renommage en snake_case standardisé pour le DWH
    df_cleaned = df.rename(
        columns={
            "ID": "customer_id",
            "Year_Birth": "year_birth",
            "Education": "education",
            "Marital_Status": "marital_status",
            "Income": "income",
            "Kidhome": "kidhome",
            "Teenhome": "teenhome",
            "Dt_Customer": "dt_customer",
            "Recency": "recency",
            "MntWines": "mnt_wines",
            "MntFruits": "mnt_fruits",
            "MntMeatProducts": "mnt_meat_products",
            "MntFishProducts": "mnt_fish_products",
            "MntSweetProducts": "mnt_sweet_products",
            "MntGoldProds": "mnt_gold_prods",
            "NumDealsPurchases": "num_deals_purchases",
            "NumWebPurchases": "num_web_purchases",
            "NumCatalogPurchases": "num_catalog_purchases",
            "NumStorePurchases": "num_store_purchases",
            "NumWebVisitsMonth": "num_web_visits_month",
            "AcceptedCmp1": "accepted_cmp1",
            "AcceptedCmp2": "accepted_cmp2",
            "AcceptedCmp3": "accepted_cmp3",
            "AcceptedCmp4": "accepted_cmp4",
            "AcceptedCmp5": "accepted_cmp5",
            "Complain": "complain",
            "Z_CostContact": "z_cost_contact",
            "Z_Revenue": "z_revenue",
            "Response": "response",
            "Promo_Code": "promo_code",
        }
    )
    df_cleaned["cleaned_at"] = datetime.now(timezone.utc)

    rows_out = len(df_cleaned)

    # Écriture dans cleaned.marketing_campaign_cleaned
    cleaned_table = "marketing_campaign_cleaned"
    df_cleaned.to_sql(
        name=cleaned_table,
        con=engine,
        schema=SCHEMAS["cleaned"],
        if_exists="replace",
        index=False,
        method="multi",
        chunksize=500,
    )

    logger.info(
        "Résumé nettoyage -> Entrée: %d | Doublons exacts: %d | Doublons ID: %d | "
        "Income NULL imputés: %d | Income outliers: %d | Year_Birth outliers: %d | "
        "Lignes 'No Promotion': %d | [COMPTEUR SORTIE]: %d",
        rows_in,
        exact_dups,
        id_dups,
        null_income_count,
        outlier_income_count,
        outlier_birth_count,
        no_promo_count,
        rows_out,
    )

    return {
        "rows_in": rows_in,
        "rows_out": rows_out,
        "exact_dups": exact_dups,
        "id_dups": id_dups,
        "null_income_count": null_income_count,
        "outlier_income_count": outlier_income_count,
        "outlier_birth_count": outlier_birth_count,
        "no_promo_count": no_promo_count,
    }


if __name__ == "__main__":
    run_clean_data()