import pandas as pd

# CSV تمیزت
df = pd.read_csv("daily_tasks/day_4/cleaned_sat_results.csv")

# طول dbn حساب می‌کنیم
df["dbn_len"] = df["dbn"].astype(str).str.len()

# هرچی طولش >10 باشه رو پیدا کن
bad = df[df["dbn_len"] > 10][["dbn", "dbn_len", "school_name"]]

print("rows >", len(bad))
print(bad.head(20).to_string(index=False))
