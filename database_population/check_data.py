import os, pandas as pd
from sqlalchemy import create_engine

DB_USER = os.getenv("DB_USER","postgres")
DB_PASS = os.getenv("DB_PASS","Saramahdi6959")
DB_HOST = os.getenv("DB_HOST","localhost")
DB_PORT = os.getenv("DB_PORT","5432")
DB_NAME = os.getenv("DB_NAME","training_db")  

engine = create_engine(
    f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

print("✅ Current DB:", DB_NAME)

try:
    cnt = pd.read_sql("SELECT COUNT(*) AS n FROM mahdi_sat_scores", engine)
    print("\nRow count:")
    print(cnt)

    head = pd.read_sql("SELECT * FROM mahdi_sat_scores LIMIT 5", engine)
    print("\nFirst 5 rows:")
    print(head)
except Exception as e:
    print("❌ Query failed:", e)

    