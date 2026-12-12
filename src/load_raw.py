# Stage 1 — load raw source extracts into DuckDB, unmodified.

from datetime import datetime, timezone
from pathlib import Path

import duckdb
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
DB = ROOT / "warehouse" / "renova.duckdb"

LOADED_AT = datetime.now(timezone.utc)

def load_raw_table(con, filename: str, table: str) -> int:
    df = pd.read_csv(RAW / filename, dtype=str, keep_default_na=False)
    df["dwh_loaded_at"] = LOADED_AT
    df["dwh_source_file"] = filename

    con.register("_incoming", df)
    con.execute(f"CREATE OR REPLACE TABLE raw.{table} AS SELECT * FROM _incoming")
    con.unregister("_incoming")

    print(f"  {table:<20} {len(df):>7,} rows  {len(df.columns):>3} cols")
    return len(df)

if __name__ == "__main__":
    DB.parent.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(str(DB))
    con.execute("CREATE SCHEMA IF NOT EXISTS raw")

    print(f"Loading raw @ {LOADED_AT:%Y-%m-%d %H:%M:%S} UTC")

    load_raw_table(con, "customers_master.csv",   "customers_master")
    load_raw_table(con, "sales_orders.csv",       "sales_orders")
    load_raw_table(con, "sales_order_lines.csv",  "sales_order_lines")
    load_raw_table(con, "invoices_payments.csv",  "invoices_payments")
    load_raw_table(con, "repair_jobs.csv",        "repair_jobs")
    load_raw_table(con, "device_intake.csv",      "device_intake")
    load_raw_table(con, "trainees.csv",           "trainees")
    load_raw_table(con, "wc_pipeline.csv",        "wc_pipeline")
    load_raw_table(con, "hub_costs.csv",          "hub_costs")

    con.close()