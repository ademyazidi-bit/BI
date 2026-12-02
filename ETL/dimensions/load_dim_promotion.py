# ETL/dimensions/load_dim_promotion.py
from pathlib import Path
import sys
from sqlalchemy import text

sys.path.append(str(Path(__file__).resolve().parents[1]))
from config import SCHEMAS, ensure_schemas, get_engine, get_logger

logger = get_logger("ETL.dim_promotion")

PROMOTIONS = [
    {"PromotionKey": -1, "PromotionCode": "NO_PROMOTION", "PromotionName": "No Promotion", "IsPlaceholder": True},
    {"PromotionKey": 1, "PromotionCode": "AcceptedCmp1", "PromotionName": "Campaign 1", "IsPlaceholder": False},
    {"PromotionKey": 2, "PromotionCode": "AcceptedCmp2", "PromotionName": "Campaign 2", "IsPlaceholder": False},
    {"PromotionKey": 3, "PromotionCode": "AcceptedCmp3", "PromotionName": "Campaign 3", "IsPlaceholder": False},
    {"PromotionKey": 4, "PromotionCode": "AcceptedCmp4", "PromotionName": "Campaign 4", "IsPlaceholder": False},
    {"PromotionKey": 5, "PromotionCode": "AcceptedCmp5", "PromotionName": "Campaign 5", "IsPlaceholder": False},
]


def run_load_dim_promotion() -> int:
    engine = get_engine()
    ensure_schemas(engine)
    dwh_schema = SCHEMAS["dwh"]

    upsert_sql = text(f"""
        INSERT INTO {dwh_schema}."Dim_Promotion" ("PromotionKey", "PromotionCode", "PromotionName", "IsPlaceholder")
        VALUES (:PromotionKey, :PromotionCode, :PromotionName, :IsPlaceholder)
        ON CONFLICT ("PromotionKey") DO UPDATE SET
            "PromotionCode" = EXCLUDED."PromotionCode",
            "PromotionName" = EXCLUDED."PromotionName",
            "IsPlaceholder" = EXCLUDED."IsPlaceholder";
    """)

    with engine.begin() as conn:
        conn.execute(upsert_sql, PROMOTIONS)

    logger.info("Chargement Dim_Promotion (SCD Type 1) terminé : %d lignes (dont -1 = No Promotion)", len(PROMOTIONS))
    return len(PROMOTIONS)


if __name__ == "__main__":
    run_load_dim_promotion()
