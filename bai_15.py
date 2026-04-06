from pathlib import Path

import numpy as np
import pandas as pd


file_path = Path(__file__).with_name("diem_sinhvien.csv")
df = pd.read_csv(file_path)
df["DiemTB"] = 0.2 * df["DiemQT"] + 0.3 * df["DiemGK"] + 0.5 * df["DiemCK"]
df["KetQua"] = np.where(df["DiemTB"] >= 4.0, "Do", "Truot")

so_luong = pd.crosstab(df["Lop"], df["KetQua"])
print("So luong do, truot theo lop:")
print(so_luong)

ty_le = pd.crosstab(df["Lop"], df["KetQua"], normalize="index") * 100
print("\nTy le do, truot theo lop (%):")
print(ty_le.round(2))
