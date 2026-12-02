# ETL/raw/load_raw.py
from datetime import datetime, timezone
from pathlib import Path
import sys
import pandas as pd

sys.path.append(str(Path(__file__).resolve().parents[1]))
from config import DATA_FILE, SCHEMAS, ensure_schemas, get_engine, get_logger

logger = get_logger("ETL.raw")


def run_load_raw(csv_path: Path = DATA_FILE, if_exists: str = "replace") -> int:
    if not csv_path.exists():
        raise FileNotFoundError(f"Fichier source introuvable : {csv_path}")

    logger.info("Lecture du CSV brut : %s", csv_path)
    # dtype=str / keep_default_na=True préserve les données brutes sans conversion implicite
    df_raw = pd.read_csv(csv_path, sep="\t", dtype=str)
    input_rows = len(df_raw)
    logger.info("Lignes lues depuis le CSV : %d | Colonnes : %d", input_rows, len(df_raw.columns))

    # Métadonnées techniques de chargement (sans modifier les données métier)
    df_raw["loaded_at"] = datetime.now(timezone.utc)
    df_raw["source_file"] = csv_path.name

    engine = get_engine()
    ensure_schemas(engine)

    table_name = "marketing_campaign_raw"
    df_raw.to_sql(
        name=table_name,
        con=engine,
        schema=SCHEMAS["raw"],
        if_exists=if_exists,
        index=False,
        method="multi",
        chunksize=500,
    )

    logger.info(
        "Chargement RAW terminé -> %s.%s (%d lignes insérées)",
        SCHEMAS["raw"],
        table_name,
        input_rows,
    )
    return input_rows


if __name__ == "__main__":
    run_load_raw()