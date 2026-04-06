from pathlib import Path

import numpy as np
import pandas as pd


file_path = Path(__file__).with_name("diem_sinhvien.csv")
df = pd.read_csv(file_path)

print("5 dong dau:")
print(df.head())

print("\n5 dong cuoi:")
print(df.tail())

print("\nThong tin du lieu:")
df.info()

print("\nThong ke mo ta cac cot so:")
print(df.describe())
