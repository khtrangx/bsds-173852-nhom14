"""Tạo bộ dữ liệu mẫu đã bỏ định danh cho case study: python scripts/tao_du_lieu_case_study.py

Bỏ ID, ID_fam, region; đổi mã psu thành số thứ tự ngẫu nhiên (seed 42); giữ mọi dòng để thiết kế mẫu còn đúng."""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data/processed/du_lieu_kho_mat_phan_tich_2012.csv", encoding="utf-8-sig")
rng = np.random.default_rng(42)
psu = df["psu"].unique()
mapping = dict(zip(psu, rng.permutation(len(psu)) + 1))
out = df.drop(columns=["ID", "ID_fam", "region"]).assign(psu=df["psu"].map(mapping))
out = out.sample(frac=1, random_state=42).reset_index(drop=True)
out.to_csv(ROOT / "reports/case_study/du_lieu_mau_an_danh.csv", index=False, encoding="utf-8-sig")
print("Đã lưu", out.shape)
