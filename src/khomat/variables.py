"""Định nghĩa biến, nhãn và ma trận thiết kế cho mô hình (được khóa trong docs/05_STATISTICAL_ANALYSIS_PLAN.md)."""
from __future__ import annotations

import numpy as np
import pandas as pd

RANDOM_SEED = 42
DATA_FILE = "data/processed/du_lieu_kho_mat_phan_tich_2012.csv"

OUTCOMES = {
    "E_DES_dg": "Khô mắt - bác sĩ chẩn đoán",
    "E_DES_ds": "Khô mắt - có triệu chứng",
    "khomat_cd_hoac_tc": "Khô mắt - chẩn đoán HOẶC triệu chứng",
}
MODEL_NAMES = {"E_DES_dg": "MH1", "E_DES_ds": "MH2", "khomat_cd_hoac_tc": "MH3"}

# (biến, nhãn biến, mức tham chiếu, {mã: nhãn mức})
PREDICTORS = [
    ("sex", "Giới", 1, {1: "Nam", 2: "Nữ"}),
    ("nhom_tuoi", "Nhóm tuổi", 1, {1: "19-29", 2: "30-39", 3: "40-49", 4: "50-59", 5: "60-69", 6: "70+"}),
    ("edu", "Học vấn", 1, {1: "Tiểu học trở xuống", 2: "THCS", 3: "THPT", 4: "Đại học trở lên"}),
    ("ho_incm", "Thu nhập hộ", 1, {1: "Thấp", 2: "Trung bình thấp", 3: "Trung bình cao", 4: "Cao"}),
    ("E_Q_SUN", "Tiếp xúc nắng/ngày", 1, {1: "<2 giờ", 2: "2-5 giờ", 3: ">=5 giờ"}),
    ("E_PEO", "Từng phẫu thuật mắt", 0, {0: "Không", 1: "Có"}),
    ("E_Q_FAM", "Tiền sử gia đình bệnh mắt", 0, {0: "Không", 1: "Có"}),
]

# Biến bổ sung chỉ dùng trong phân tích độ nhạy
EXTRA_PREDICTORS = [
    ("town_t", "Khu vực", 1, {1: "Thành thị", 2: "Nông thôn"}),
    ("occp", "Nghề nghiệp", 7, {1: "Quản lý, chuyên gia", 2: "Văn phòng", 3: "Dịch vụ, bán hàng",
                                 4: "Nông lâm ngư", 5: "Thợ, vận hành máy", 6: "Lao động giản đơn",
                                 7: "Không có việc làm"}),
]

PREDICTOR_INFO = {p[0]: p for p in PREDICTORS + EXTRA_PREDICTORS}


def dummy_columns(var: str) -> list[str]:
    _, _, ref, levels = PREDICTOR_INFO[var]
    return [f"{var}__{k}" for k in levels if k != ref]


def design_matrix(df: pd.DataFrame, predictors: list[str] | None = None, intercept: bool = True) -> pd.DataFrame:
    """Mã hóa dummy (reference coding). NaN ở biến gốc -> NaN ở mọi cột dummy của biến đó."""
    predictors = predictors or [p[0] for p in PREDICTORS]
    X = pd.DataFrame(index=df.index)
    if intercept:
        X["const"] = 1.0
    for var in predictors:
        _, _, ref, levels = PREDICTOR_INFO[var]
        miss = df[var].isna()
        for k in levels:
            if k == ref:
                continue
            X[f"{var}__{k}"] = np.where(miss, np.nan, (df[var] == k).astype(float))
    return X


def term_label(col: str) -> tuple[str, str]:
    """'sex__2' -> ('Giới', 'Nữ (so với Nam)')."""
    var, code = col.split("__")
    _, label, ref, levels = PREDICTOR_INFO[var]
    code = int(float(code))
    return label, f"{levels[code]} (so với {levels[ref]})"


def load_data(path: str = DATA_FILE) -> pd.DataFrame:
    return pd.read_csv(path, encoding="utf-8-sig")
