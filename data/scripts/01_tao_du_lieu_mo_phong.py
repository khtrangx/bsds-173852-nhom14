"""Sinh bộ dữ liệu MÔ PHỎNG cùng cấu trúc với tệp phân tích KNHANES 2012: python data/scripts/01_tao_du_lieu_mo_phong.py

Vì sao cần: dữ liệu KNHANES cấp cá nhân phải đăng ký và đồng ý điều khoản của KDCA nên không được đưa lên GitHub
(docs/DECISIONS.md của mẫu học phần: "Dữ liệu hạn chế truy cập: chỉ commit script và manifest").
Tệp mô phỏng giúp người chấm chạy lại toàn bộ notebook từ kernel sạch mà không cần tệp gốc.

Cách sinh: KHÔNG đọc dữ liệu thật. Mọi tham số bên dưới là số tổng hợp (tỷ lệ biên, số cụm mỗi tầng, OR đã công bố
trong reports/tables/03_hoi_quy_da_bien.csv). Mỗi biến được rút độc lập, kết cục sinh từ mô hình logistic,
nên không có dòng nào tương ứng với người thật. Mã PSU, hộ, cá nhân là mã giả bắt đầu bằng "M".
Kết quả chạy trên dữ liệu mô phỏng KHÔNG dùng để kết luận; chúng được ghi vào reports/mo_phong/ (không commit).

Đầu ra: data/processed/du_lieu_mo_phong_2012.csv (5.990 dòng × 27 cột, seed = 42, giấy phép CC0 1.0).
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "processed" / "du_lieu_mo_phong_2012.csv"
N = 5990
rng = np.random.default_rng(42)

# Số cụm (PSU) mỗi tầng, giống thiết kế KNHANES 2012: 25 tầng, 192 cụm -> bậc tự do thiết kế 167
PSU_MOI_TANG = [16, 6, 4, 5, 3, 6, 7, 22, 6, 2, 6, 24, 7, 5, 6, 8, 3, 10, 20, 4, 3, 5, 4, 7, 3]

# Tỷ lệ biên (đã làm tròn) của tệp phân tích; khóa NaN = tỷ lệ thiếu
BIEN = {
    "region": {i + 1: p for i, p in enumerate([.2125, .0558, .0521, .0599, .0311, .0322, .0264, .2077, .0306, .027,
                                                .0397, .0419, .0421, .0614, .0583, .0214])},
    "town_t": {1: .794, 2: .206},
    "sex": {1: .4182, 2: .5818},
    "incm": {1: .2451, 2: .2467, 3: .2436, 4: .2481, np.nan: .0165},
    "ho_incm": {1: .19, 2: .2561, 3: .2574, 4: .28, np.nan: .0165},
    "edu": {1: .2409, 2: .1003, 3: .3124, 4: .28, np.nan: .0664},
    "occp": {1: .1207, 2: .0758, 3: .1095, 4: .0721, 5: .0805, 6: .0838, 7: .3903, np.nan: .0673},
    "E_Q_EX": {1: .0671, 2: .2656, 3: .1578, 4: .2159, 5: .2716, np.nan: .022},
    "E_Q_SUN": {1: .6638, 2: .2147, 3: .0983, np.nan: .0232},
    "E_Q_FAM": {0: .7766, 1: .2013, np.nan: .022},
    "E_PEO": {0: .7917, 1: .1598, np.nan: .0486},
    "E_VS_MYO": {0: .496, 1: .4254, np.nan: .0786},
    "E_VS_HYPER": {0: .7514, 1: .1699, np.nan: .0786},
    "E_VS_AST": {0: .2821, 1: .6392, np.nan: .0786},
    "E_VS_TY": {0: .5508, 1: .3953, np.nan: .0539},
}
# Phân bố tuổi theo khoảng (19–29, 30–39, ..., 70–79, 80 = mã trần)
TUOI = [((19, 29), .1109), ((30, 39), .1696), ((40, 49), .1701), ((50, 59), .1896), ((60, 69), .176), ((70, 79), .1497),
        ((80, 80), .0341)]


def rut(dist, n):
    keys = list(dist)
    p = np.array(list(dist.values()), float)
    return np.array(keys, dtype=float)[rng.choice(len(keys), size=n, p=p / p.sum())]


def logit_inv(x):
    return 1 / (1 + np.exp(-x))


def chinh_he_so_chan(lp, muc_tieu):
    return brentq(lambda a: logit_inv(a + lp).mean() - muc_tieu, -10, 10)


# 1) Thiết kế mẫu: tầng, cụm, hộ, cá nhân (mã giả)
tang, psu = [], []
dem = 0
for t, k in enumerate(PSU_MOI_TANG):
    for _ in range(k):
        dem += 1
        tang.append(501 + t)
        psu.append(f"M{dem:03d}")
psu_cua_nguoi = np.sort(rng.choice(len(psu), size=N))
psu_cua_nguoi[:len(psu)] = np.arange(len(psu))  # mỗi cụm có ít nhất 1 người
psu_cua_nguoi = np.sort(psu_cua_nguoi)
rows = []
for j in range(len(psu)):
    n_j = int((psu_cua_nguoi == j).sum())
    ho, stt, i = 1, 1, 0
    while i < n_j:
        rows.append((f"{psu[j]}{ho:04d}{stt:02d}", f"{psu[j]}{ho:04d}", tang[j], psu[j]))
        i += 1
        if stt >= rng.integers(1, 4):
            ho, stt = ho + 1, 1
        else:
            stt += 1
df = pd.DataFrame(rows, columns=["ID", "ID_fam", "kstrata", "psu"])

# 2) Biến nền
for c, d in BIEN.items():
    df[c] = rut(d, N)
k = rng.choice(len(TUOI), size=N, p=[p for _, p in TUOI])
df["age"] = [float(rng.integers(TUOI[i][0][0], TUOI[i][0][1] + 1)) for i in k]
df["wt_itvex"] = np.clip(rng.lognormal(8.47, 0.87, N), 75.0, 46000.0)

# 3) Kết cục: triệu chứng (ds) trước, chẩn đoán (dg) có điều kiện theo ds; hệ số lấy gần OR đã công bố
nhom_tuoi = pd.cut(df["age"], bins=[18, 29, 39, 49, 59, 69, 200], labels=[1, 2, 3, 4, 5, 6]).astype(float)
f = lambda c, v: (df[c] == v).astype(float).to_numpy()
lp_ds = (np.log(2.65) * f("sex", 2) + np.log(1.85) * f("E_PEO", 1) + np.log(1.3) * f("E_Q_FAM", 1)
         + np.log(1.4) * (nhom_tuoi >= 5).to_numpy() + np.log(1.19) * f("edu", 4))
ds = rng.random(N) < logit_inv(chinh_he_so_chan(lp_ds, .216) + lp_ds)
lp_dg = (np.log(1.5) * f("sex", 2) + np.log(2.0) * np.isin(df["edu"], [2, 3, 4]) + np.log(1.4) * f("E_PEO", 1))
a1 = chinh_he_so_chan(lp_dg[ds], .50)
a0 = chinh_he_so_chan(lp_dg[~ds], .035)
dg = rng.random(N) < logit_inv(np.where(ds, a1, a0) + lp_dg)
df["E_DES_ds"], df["E_DES_dg"] = ds.astype(float), dg.astype(float)
thieu = rng.random(N) < .0487  # thiếu cả hai câu hỏi khô mắt
df.loc[thieu, ["E_DES_dg", "E_DES_ds"]] = np.nan
df.loc[(~thieu) & (rng.random(N) < .0025), "E_DES_ds"] = np.nan  # vài ca chỉ thiếu triệu chứng

# 4) Biến tạo thêm theo đúng quy tắc trong codebook
dgs, dss = df["E_DES_dg"], df["E_DES_ds"]
df["khomat_cd_hoac_tc"] = np.where((dgs == 1) | (dss == 1), 1.0, np.where((dgs == 0) & (dss == 0), 0.0, np.nan))
df["khomat_4nhom"] = np.select([(dgs == 0) & (dss == 0), (dgs == 0) & (dss == 1), (dgs == 1) & (dss == 0),
                                (dgs == 1) & (dss == 1)], [0.0, 1.0, 2.0, 3.0], default=np.nan)
df["nhom_tuoi"] = nhom_tuoi
df["nhom_tuoi_nhan"] = pd.cut(df["age"], bins=[18, 29, 39, 49, 59, 69, 200],
                              labels=["19-29", "30-39", "40-49", "50-59", "60-69", "70+"]).astype(str)
df["kstrata"] = df["kstrata"].astype(float)

COT = ["ID", "ID_fam", "region", "town_t", "sex", "age", "incm", "ho_incm", "edu", "occp", "kstrata", "psu", "wt_itvex",
       "E_Q_EX", "E_Q_SUN", "E_Q_FAM", "E_PEO", "E_DES_dg", "E_DES_ds", "E_VS_MYO", "E_VS_HYPER", "E_VS_AST", "E_VS_TY",
       "khomat_cd_hoac_tc", "khomat_4nhom", "nhom_tuoi", "nhom_tuoi_nhan"]
OUT.parent.mkdir(parents=True, exist_ok=True)
df[COT].to_csv(OUT, index=False, encoding="utf-8-sig")
print("Đã sinh dữ liệu mô phỏng:", OUT.relative_to(ROOT), df.shape)
