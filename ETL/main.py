# ETL/main.py
import argparse
from pathlib import Path
import sys
import time
from sqlalchemy import text

ETL_DIR = Path(__file__).resolve().parent
PROJECT_DIR = ETL_DIR.parent
DDL_FILE = PROJECT_DIR / "SQL" / "create_dwh.sql"

sys.path.extend([
    str(ETL_DIR),
    str(ETL_DIR / "raw"),
    str(ETL_DIR / "cleaned"),
    str(ETL_DIR / "dimensions"),
])

from config import SCHEMAS, ensure_schemas, get_engine, get_logger
from load_raw import run_load_raw
from clean_data import run_clean_data
from load_dim_time import run_load_dim_time
from load_dim_product import run_load_dim_product
from load_dim_customer import run_load_dim_customer
from load_dim_promotion import run_load_dim_promotion

logger = get_logger("ETL.main")


def ensure_dwh_ddl() -> None:
    """Applique le script DDL de Membre A (SQL/create_dwh.sql) si présent."""
    if not DDL_FILE.exists():
        raise FileNotFoundError(f"Script DDL introuvable : {DDL_FILE}")

    raw_sql = DDL_FILE.read_text(encoding="utf-8")
    # Retirer BEGIN; / COMMIT; car SQLAlchemy gère déjà la transaction via engine.begin()
    statements = [
        line for line in raw_sql.splitlines()
        if line.strip().upper() not in ("BEGIN;", "COMMIT;")
    ]
    ddl_sql = "\n".join(statements)

    engine = get_engine()
    ensure_schemas(engine)
    with engine.begin() as conn:
        conn.exec_driver_sql(ddl_sql)
    logger.info("Structure DWH vérifiée via %s", DDL_FILE)


def reset_warehouse() -> None:
    """Remise à zéro des données pour un test 'from scratch' sans détruire le DDL de Membre A."""
    ensure_dwh_ddl()
    engine = get_engine()
    logger.warning("Vidage complet des tables raw, cleaned et dwh...")
    with engine.begin() as conn:
        conn.execute(text(f'DROP TABLE IF EXISTS {SCHEMAS["raw"]}.marketing_campaign_raw;'))
        conn.execute(text(f'DROP TABLE IF EXISTS {SCHEMAS["cleaned"]}.marketing_campaign_cleaned;'))
        conn.execute(text(f'''
            TRUNCATE TABLE
                {SCHEMAS["dwh"]}."Fact_Campaign_Engagement",
                {SCHEMAS["dwh"]}."Fact_Sales",
                {SCHEMAS["dwh"]}."Dim_Customer",
                {SCHEMAS["dwh"]}."Dim_Product",
                {SCHEMAS["dwh"]}."Dim_Promotion",
                {SCHEMAS["dwh"]}."Dim_Time"
            RESTART IDENTITY CASCADE;
        '''))
    logger.info("Tables vidées et prêtes pour rechargement depuis zéro.")


def run_facts_placeholder() -> None:
    """Point d'intégration pour les scripts de Membre C (Fact_Sales / Fact_Campaign_Engagement)."""
    fact_script = ETL_DIR / "facts" / "load_facts.py"
    if fact_script.exists():
        sys.path.append(str(ETL_DIR / "facts"))
        import load_facts
        load_facts.run_load_facts()
    else:
        logger.info("Étape Faits ignorée pour l'instant (ETL/facts/load_facts.py non encore livré par Membre C).")


def main(reset: bool = False) -> None:
    start_ts = time.perf_counter()
    logger.info("==========================================================")
    logger.info("DÉMARRAGE DU PIPELINE ETL (reset=%s)", reset)
    logger.info("==========================================================")

    steps = [
        ("1. Extraction & Chargement RAW", run_load_raw),
        ("2. Nettoyage & Standardisation CLEANED", run_clean_data),
        ("3. Dimension Dim_Time", run_load_dim_time),
        ("4. Dimension Dim_Product", run_load_dim_product),
        ("5. Dimension Dim_Customer (SCD1)", run_load_dim_customer),
        ("6. Dimension Dim_Promotion (SCD1)", run_load_dim_promotion),
        ("7. Tables de Faits (Membre C)", run_facts_placeholder),
    ]

    try:
        if reset:
            reset_warehouse()
        else:
            ensure_dwh_ddl()

        for step_name, step_fn in steps:
            step_start = time.perf_counter()
            logger.info(">>> Début étape : %s", step_name)
            step_fn()
            elapsed = time.perf_counter() - step_start
            logger.info("<<< Fin étape : %s (%.2fs)", step_name, elapsed)

        total_elapsed = time.perf_counter() - start_ts
        logger.info("PIPELINE ETL TERMINÉ AVEC SUCCÈS en %.2fs", total_elapsed)

    except Exception as exc:
        logger.exception("ARRÊT CRITIQUE DU PIPELINE ETL suite à une erreur : %s", exc)
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Script maître ETL BI Marketing")
    parser.add_argument("--reset", action="store_true", help="Vide les tables et recharge depuis zéro")
    args = parser.parse_args()
    main(reset=args.reset)
