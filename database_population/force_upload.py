import os, pandas as pd, numpy as np, psycopg2
from psycopg2.extras import execute_batch

CSV = "daily_tasks/day_4/cleaned_sat_results.csv"
TABLE = "mahdi_sat_scores"

# 1) Read CSV
df = pd.read_csv(CSV)
print(f"🔎 Loaded CSV: {CSV} — rows={len(df)}")

# --- Clean DBN to fit VARCHAR(10) and be alphanumeric ---
df["dbn"] = (
    df["dbn"].astype(str).str.strip()
      # split on any non-alphanumeric (/, space, dash, etc.) and take the first token
      .str.split(r"[^0-9A-Za-z]+").str[0]
      .str[:10]  # enforce max length 10
)

# drop rows with empty dbn after cleaning
df = df[df["dbn"].notna() & (df["dbn"].str.len() > 0)].copy()

# اگر بعد از تمیزکاری، چند ردیف به یک dbn تبدیل شدند، اولین رکورد را نگه دار
df = df.sort_values(["dbn"]).drop_duplicates(subset=["dbn"], keep="first").reset_index(drop=True)

# 2) Cast types to match table schema
int_cols = ["num_test_takers","sat_critical_reading_avg","sat_math_avg","sat_writing_avg","academic_tier_rating"]
for c in int_cols:
    if c in df.columns:
        df[c] = pd.to_numeric(df[c], errors="coerce").round().astype("Int64")

if "pct_students_tested" in df.columns:
    df["pct_students_tested"] = pd.to_numeric(df["pct_students_tested"], errors="coerce")

# minimal required columns check
required = ["dbn","school_name","num_test_takers","sat_critical_reading_avg","sat_math_avg","sat_writing_avg","pct_students_tested","academic_tier_rating"]
missing = [c for c in required if c not in df.columns]
if missing:
    raise SystemExit(f"❌ Missing columns in CSV: {missing}")

rows = df.where(pd.notnull(df), None).to_dict(orient="records")

# 3) Connect
dsn = (
    f"host={os.getenv('DB_HOST','127.0.0.1')} "
    f"port={os.getenv('DB_PORT','5432')} "
    f"dbname={os.getenv('DB_NAME','training_db')} "
    f"user={os.getenv('DB_USER','postgres')} "
    f"password={os.getenv('DB_PASS','postgres')}"
)
print(f"🔌 Connecting with DSN: host={os.getenv('DB_HOST','127.0.0.1')} db={os.getenv('DB_NAME','training_db')} user={os.getenv('DB_USER','postgres')}")

conn = psycopg2.connect(dsn)
conn.autocommit = False

DDL = f"""
CREATE TABLE IF NOT EXISTS {TABLE} (
  dbn VARCHAR(10) PRIMARY KEY,
  school_name TEXT,
  num_test_takers INT,
  sat_critical_reading_avg INT,
  sat_math_avg INT,
  sat_writing_avg INT,
  pct_students_tested DOUBLE PRECISION,
  academic_tier_rating INT
);
"""

UPSERT = f"""
INSERT INTO {TABLE} (
  dbn, school_name, num_test_takers,
  sat_critical_reading_avg, sat_math_avg, sat_writing_avg,
  pct_students_tested, academic_tier_rating
) VALUES (
  %(dbn)s, %(school_name)s, %(num_test_takers)s,
  %(sat_critical_reading_avg)s, %(sat_math_avg)s, %(sat_writing_avg)s,
  %(pct_students_tested)s, %(academic_tier_rating)s
)
ON CONFLICT (dbn) DO UPDATE SET
  school_name = EXCLUDED.school_name,
  num_test_takers = EXCLUDED.num_test_takers,
  sat_critical_reading_avg = EXCLUDED.sat_critical_reading_avg,
  sat_math_avg = EXCLUDED.sat_math_avg,
  sat_writing_avg = EXCLUDED.sat_writing_avg,
  pct_students_tested = EXCLUDED.pct_students_tested,
  academic_tier_rating = EXCLUDED.academic_tier_rating;
"""

try:
    with conn.cursor() as cur:
        cur.execute(DDL)
        print(f"🧱 Ensured table exists: {TABLE}")
        execute_batch(cur, UPSERT, rows, page_size=200)
        print(f"📥 Upsert queued: {len(rows)} rows")
    conn.commit()
    print("✅ Commit done.")
except Exception as e:
    conn.rollback()
    print("❌ Insert failed; rolled back.")
    raise
finally:
    conn.close()
