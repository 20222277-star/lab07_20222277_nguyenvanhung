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

print("Thong ke theo gioi tinh:")
print(df["GioiTinh"].value_counts())

print("\nThong ke theo lop:")
print(df["Lop"].value_counts())

print("\nThong ke theo chuyen nganh:")
print(df["ChuyenNganh"].value_counts())

print("\nThong ke theo xep loai:")
print(df["XepLoai"].value_counts())
