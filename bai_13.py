from pathlib import Path

import pandas as pd


file_path = Path(__file__).with_name("diem_sinhvien.csv")
df = pd.read_csv(file_path)
df["DiemTB"] = 0.2 * df["DiemQT"] + 0.3 * df["DiemGK"] + 0.5 * df["DiemCK"]

df["XepHangTrongLop"] = df.groupby("Lop")["DiemTB"].rank(
    ascending=False,
    method="dense",
)

print(
    df[["HoTen", "Lop", "DiemTB", "XepHangTrongLop"]]
    .sort_values(["Lop", "XepHangTrongLop"])
)
