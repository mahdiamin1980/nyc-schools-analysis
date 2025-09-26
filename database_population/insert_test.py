import os, pandas as pd, numpy as np
from sqlalchemy import create_engine

csv_path = "daily_tasks/day_4/cleaned_sat_results.csv"
df = pd.read_csv(csv_path)

expected = [
    "dbn","school_name","num_test_takers",
    "sat_critical_reading_avg","sat_math_avg","sat_writing_avg",
    "pct_students_tested","academic_tier_rating"
]
missing = [c for c in expected if c not in df.columns]
if missing:
    raise ValueError(f"Missing columns in CSV: {missing}")


int_cols = ["num_test_takers","sat_critical_reading_avg","sat_math_avg","sat_writing_avg","academic_tier_rating"]
for c in int_cols:
    df[c] = pd.to_numeric(df[c], errors="coerce").round().astype("Int64")  # nullable int

if "pct_students_tested" in df.columns:
    df["pct_students_tested"] = pd.to_numeric(df["pct_students_tested"], errors="coerce")

u = os.getenv("DB_USER","postgres"); p = os.getenv("DB_PASS","postgres")
h = os.getenv("DB_HOST","127.0.0.1"); port = os.getenv("DB_PORT","5432")
db = os.getenv("DB_NAME","training_db")

engine = create_engine(f"postgresql+psycopg2://{u}:{p}@{h}:{port}/{db}")


df.to_sql(
    "mahdi_sat_scores",
    engine,
    if_exists="append",
    index=False,
    chunksize=500,
    method="multi"
)

print("✅ to_sql append done.")
