# ETL/dimensions/load_dim_product.py
from pathlib import Path
import sys
from sqlalchemy import text

sys.path.append(str(Path(__file__).resolve().parents[1]))
from config import SCHEMAS, ensure_schemas, get_engine, get_logger

logger = get_logger("ETL.dim_product")

PRODUCTS = [
    {"ProductCategory": "Wines", "SourceColumn": "MntWines"},
    {"ProductCategory": "Fruits", "SourceColumn": "MntFruits"},
    {"ProductCategory": "Meat", "SourceColumn": "MntMeatProducts"},
    {"ProductCategory": "Fish", "SourceColumn": "MntFishProducts"},
    {"ProductCategory": "Sweets", "SourceColumn": "MntSweetProducts"},
    {"ProductCategory": "Gold", "SourceColumn": "MntGoldProds"},
]


def run_load_dim_product() -> int:
    engine = get_engine()
    ensure_schemas(engine)
    dwh_schema = SCHEMAS["dwh"]

    upsert_sql = text(f"""
        INSERT INTO {dwh_schema}."Dim_Product" ("ProductCategory", "SourceColumn")
        VALUES (:ProductCategory, :SourceColumn)
        ON CONFLICT ("ProductCategory") DO UPDATE SET
            "SourceColumn" = EXCLUDED."SourceColumn";
    """)

    with engine.begin() as conn:
        conn.execute(upsert_sql, PRODUCTS)

    logger.info("Chargement Dim_Product terminé : %d catégories produits", len(PRODUCTS))
    return len(PRODUCTS)


if __name__ == "__main__":
    run_load_dim_product()
