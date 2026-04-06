from pathlib import Path

import pandas as pd


def xep_loai(diem):
    if diem >= 8.5:
        return "A"
    if diem >= 7.0:
        return "B"
    if diem >= 5.5:
        return "C"
    if diem >= 4.0:
        return "D"
    return "F"


file_path = Path(__file__).with_name("diem_sinhvien.csv")
df = pd.read_csv(file_path)
df["DiemTB"] = 0.2 * df["DiemQT"] + 0.3 * df["DiemGK"] + 0.5 * df["DiemCK"]
df["XepLoai"] = df["DiemTB"].apply(xep_loai)

pivot1 = pd.pivot_table(
    df,
    index="Lop",
    columns="XepLoai",
    values="MaSV",
    aggfunc="count",
    fill_value=0,
)
print(pivot1)
