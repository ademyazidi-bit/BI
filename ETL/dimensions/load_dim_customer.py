# ETL/dimensions/load_dim_customer.py
from pathlib import Path
import sys
import pandas as pd
from sqlalchemy import text

sys.path.append(str(Path(__file__).resolve().parents[1]))
from config import SCHEMAS, ensure_schemas, get_engine, get_logger

logger = get_logger("ETL.dim_customer")


def run_load_dim_customer() -> int:
    engine = get_engine()
    ensure_schemas(engine)
    dwh_schema = SCHEMAS["dwh"]
    cleaned_schema = SCHEMAS["cleaned"]

    src_sql = f"""
        SELECT
            customer_id AS "SourceCustomerID",
            year_birth AS "YearBirth",
            education AS "Education",
            marital_status AS "MaritalStatus",
            income::numeric(12,2) AS "Income",
            kidhome AS "Kidhome",
            teenhome AS "Teenhome",
            dt_customer AS "CustomerSince",
            recency AS "RecencyDays",
            num_web_visits_month AS "WebVisitsLastMonth",
            num_deals_purchases AS "NumDealsPurchases",
            num_web_purchases AS "NumWebPurchases",
            num_catalog_purchases AS "NumCatalogPurchases",
            num_store_purchases AS "NumStorePurchases",
            (complain = 1) AS "Complain"
        FROM {cleaned_schema}.marketing_campaign_cleaned;
    """
    df_src = pd.read_sql(src_sql, con=engine)

    with engine.begin() as conn:
        conn.execute(text("DROP TABLE IF EXISTS tmp_dim_customer;"))
        conn.execute(text(f"""
            CREATE TEMP TABLE tmp_dim_customer (
                "SourceCustomerID" INTEGER,
                "YearBirth" SMALLINT,
                "Education" VARCHAR(50),
                "MaritalStatus" VARCHAR(50),
                "Income" NUMERIC(12,2),
                "Kidhome" SMALLINT,
                "Teenhome" SMALLINT,
                "CustomerSince" DATE,
                "RecencyDays" SMALLINT,
                "WebVisitsLastMonth" SMALLINT,
                "NumDealsPurchases" SMALLINT,
                "NumWebPurchases" SMALLINT,
                "NumCatalogPurchases" SMALLINT,
                "NumStorePurchases" SMALLINT,
                "Complain" BOOLEAN
            ) ON COMMIT DROP;
        """))
        df_src.to_sql("tmp_dim_customer", con=conn, if_exists="append", index=False, method="multi", chunksize=500)

        conn.execute(text(f"""
            INSERT INTO {dwh_schema}."Dim_Customer" (
                "SourceCustomerID", "YearBirth", "Education", "MaritalStatus",
                "Income", "Kidhome", "Teenhome", "CustomerSince",
                "RecencyDays", "WebVisitsLastMonth", "NumDealsPurchases",
                "NumWebPurchases", "NumCatalogPurchases", "NumStorePurchases", "Complain"
            )
            SELECT
                "SourceCustomerID", "YearBirth", "Education", "MaritalStatus",
                "Income", "Kidhome", "Teenhome", "CustomerSince",
                "RecencyDays", "WebVisitsLastMonth", "NumDealsPurchases",
                "NumWebPurchases", "NumCatalogPurchases", "NumStorePurchases", "Complain"
            FROM tmp_dim_customer
            ON CONFLICT ("SourceCustomerID") DO UPDATE SET
                "YearBirth" = EXCLUDED."YearBirth",
                "Education" = EXCLUDED."Education",
                "MaritalStatus" = EXCLUDED."MaritalStatus",
                "Income" = EXCLUDED."Income",
                "Kidhome" = EXCLUDED."Kidhome",
                "Teenhome" = EXCLUDED."Teenhome",
                "CustomerSince" = EXCLUDED."CustomerSince",
                "RecencyDays" = EXCLUDED."RecencyDays",
                "WebVisitsLastMonth" = EXCLUDED."WebVisitsLastMonth",
                "NumDealsPurchases" = EXCLUDED."NumDealsPurchases",
                "NumWebPurchases" = EXCLUDED."NumWebPurchases",
                "NumCatalogPurchases" = EXCLUDED."NumCatalogPurchases",
                "NumStorePurchases" = EXCLUDED."NumStorePurchases",
                "Complain" = EXCLUDED."Complain";
        """))

    logger.info("Chargement Dim_Customer (SCD Type 1) terminé : %d clients traités", len(df_src))
    return len(df_src)


if __name__ == "__main__":
    run_load_dim_customer()
