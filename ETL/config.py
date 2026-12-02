# ETL/config.py
import logging
import os
from pathlib import Path
from sqlalchemy import create_engine, text

# Chemins du projet
ETL_DIR = Path(__file__).resolve().parent
PROJECT_DIR = ETL_DIR.parent
DATA_FILE = PROJECT_DIR / "data" / "marketing_campaign.csv"
LOG_DIR = PROJECT_DIR / "logs"
LOG_FILE = LOG_DIR / "etl.log"

# Paramètres PostgreSQL (à aligner avec Membre A ou variables d'environnement)
DB_CONFIG = {
    "host": os.getenv("BI_DB_HOST", "localhost"),
    "port": os.getenv("BI_DB_PORT", "5432"),
    "database": os.getenv("BI_DB_NAME", "bi_marketing"),
    "user": os.getenv("BI_DB_USER", "postgres"),
    "password": os.getenv("BI_DB_PASSWORD", "admin"),
}

SCHEMAS = {
    "raw": "raw",
    "cleaned": "cleaned",
    "dwh": "dwh",
}


def get_database_url() -> str:
    return (
        f"postgresql+psycopg2://{DB_CONFIG['user']}:{DB_CONFIG['password']}"
        f"@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}"
    )


def get_engine():
    return create_engine(get_database_url(), pool_pre_ping=True)


def ensure_schemas(engine) -> None:
    """Crée les 3 schémas raw, cleaned, dwh s'ils n'existent pas encore."""
    with engine.begin() as conn:
        for schema in SCHEMAS.values():
            conn.execute(text(f"CREATE SCHEMA IF NOT EXISTS {schema};"))


def get_logger(name: str) -> logging.Logger:
    """Logger partagé écrivant dans logs/etl.log et dans la console."""
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setFormatter(formatter)

    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(stream_handler)
    return logger