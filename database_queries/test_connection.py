import os
import psycopg2
from dotenv import load_dotenv

# بارگذاری متغیرهای محیطی از فایل .env
load_dotenv()

try:
    conn = psycopg2.connect(
        dbname=os.getenv("PGDATABASE"),
        user=os.getenv("PGUSER"),
        password=os.getenv("PGPASSWORD"),
        host=os.getenv("PGHOST"),
        port=os.getenv("PGPORT"),
        sslmode=os.getenv("PGSSLMODE", "require")
    )
    cur = conn.cursor()
    cur.execute("SELECT 1;")
    print(cur.fetchone()[0])
    print("✅ Connection OK")
    cur.close()
    conn.close()
except Exception as e:
    print("❌ Connection failed:", e)
