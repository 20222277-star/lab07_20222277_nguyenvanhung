from pathlib import Path

import pandas as pd


file_path = Path(__file__).with_name("diem_sinhvien.csv")
df = pd.read_csv(file_path)

bang_cheo = pd.crosstab(df["Lop"], df["GioiTinh"])
print(bang_cheo)
