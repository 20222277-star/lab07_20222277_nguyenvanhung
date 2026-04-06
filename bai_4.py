from pathlib import Path

import pandas as pd


file_path = Path(__file__).with_name("diem_sinhvien.csv")
df = pd.read_csv(file_path)
df["DiemTB"] = 0.2 * df["DiemQT"] + 0.3 * df["DiemGK"] + 0.5 * df["DiemCK"]

print("Trung binh:", df["DiemTB"].mean())
print("Lon nhat:", df["DiemTB"].max())
print("Nho nhat:", df["DiemTB"].min())
print("Do lech chuan:", df["DiemTB"].std())
