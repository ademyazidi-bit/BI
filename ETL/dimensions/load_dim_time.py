# ETL/dimensions/load_dim_time.py
from pathlib import Path
import sys
import pandas as pd
from sqlalchemy import text

sys.path.append(str(Path(__file__).resolve().parents[1]))
from config import SCHEMAS, ensure_schemas, get_engine, get_logger

logger = get_logger("ETL.dim_time")

MONTH_NAMES = {
    1: "January", 2: "February", 3: "March", 4: "April",
    5: "May", 6: "June", 7: "July", 8: "August",
    9: "September", 10: "October", 11: "November", 12: "December",
}


def run_load_dim_time(start_date: str = "2012-01-01", end_date: str = "2015-12-31") -> int:
    engine = get_engine()
    ensure_schemas(engine)
    dwh_schema = SCHEMAS["dwh"]

    dates = pd.date_range(start=start_date, end=end_date, freq="D")
    df_time = pd.DataFrame({
        "TimeKey": dates.strftime("%Y%m%d").astype(int),
        "CalendarDate": dates.date,
        "CalendarYear": dates.year.astype(int),
        "Quarter": dates.quarter.astype(int),
        "Month": dates.month.astype(int),
        "DayOfMonth": dates.day.astype(int),
        "MonthName": dates.month.map(MONTH_NAMES),
        "IsUnknown": False,
    })

    with engine.begin() as conn:
        # Ligne inconnue (-1) requise par le DDL de Membre A
        conn.execute(text(f"""
            INSERT INTO {dwh_schema}."Dim_Time" (
                "TimeKey", "CalendarDate", "CalendarYear", "Quarter",
                "Month", "DayOfMonth", "MonthName", "IsUnknown"
            )
            VALUES (-1, NULL, NULL, NULL, NULL, NULL, NULL, TRUE)
            ON CONFLICT ("TimeKey") DO UPDATE SET
                "IsUnknown" = TRUE;
        """))

        conn.execute(text("DROP TABLE IF EXISTS tmp_dim_time;"))
        conn.execute(text(f'CREATE TEMP TABLE tmp_dim_time (LIKE {dwh_schema}."Dim_Time") ON COMMIT DROP;'))
        df_time.to_sql("tmp_dim_time", con=conn, if_exists="append", index=False, method="multi", chunksize=500)
        conn.execute(text(f"""
            INSERT INTO {dwh_schema}."Dim_Time" (
                "TimeKey", "CalendarDate", "CalendarYear", "Quarter",
                "Month", "DayOfMonth", "MonthName", "IsUnknown"
            )
            SELECT
                "TimeKey", "CalendarDate", "CalendarYear", "Quarter",
                "Month", "DayOfMonth", "MonthName", "IsUnknown"
            FROM tmp_dim_time
            ON CONFLICT ("TimeKey") DO UPDATE SET
                "CalendarDate" = EXCLUDED."CalendarDate",
                "CalendarYear" = EXCLUDED."CalendarYear",
                "Quarter" = EXCLUDED."Quarter",
                "Month" = EXCLUDED."Month",
                "DayOfMonth" = EXCLUDED."DayOfMonth",
                "MonthName" = EXCLUDED."MonthName",
                "IsUnknown" = EXCLUDED."IsUnknown";
        """))

    total_rows = len(df_time) + 1
    logger.info("Chargement Dim_Time terminé : %d lignes (dont -1 Inconnu)", total_rows)
    return total_rows


if __name__ == "__main__":
    run_load_dim_time()
