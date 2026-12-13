"""Đánh giá hiệu năng mô hình dự đoán có trọng số + bootstrap theo cụm (PSU trong tầng)."""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score, roc_auc_score


def cluster_bootstrap_indices(df: pd.DataFrame, rng: np.random.Generator, strata: str = "kstrata",
                              cluster: str = "psu") -> np.ndarray:
    """Chọn lại có hoàn lại n_h cụm trong mỗi tầng h; trả về chỉ số dòng (có lặp)."""
    idx = []
    groups = df.groupby([strata, cluster]).indices
    by_stratum: dict = {}
    for (h, c), rows in groups.items():
        by_stratum.setdefault(h, []).append(rows)
    for h, clusters in by_stratum.items():
        pick = rng.integers(0, len(clusters), size=len(clusters))
        idx.extend(clusters[i] for i in pick)
    return np.concatenate(idx)


def metrics(y: np.ndarray, p: np.ndarray, w: np.ndarray, threshold: float | None = None) -> dict:
    y, p, w = np.asarray(y, float), np.asarray(p, float), np.asarray(w, float)
    out = {
        "AUROC": roc_auc_score(y, p, sample_weight=w),
        "AUPRC": average_precision_score(y, p, sample_weight=w),
        "Brier": float(np.sum(w * (p - y) ** 2) / w.sum()),
        "O/E": float(np.sum(w * y) / np.sum(w * p)),  # hiệu chuẩn tổng thể (calibration-in-the-large)
    }
    if threshold is not None:
        pos = p >= threshold
        tp = np.sum(w * (pos & (y == 1))); fp = np.sum(w * (pos & (y == 0)))
        fn = np.sum(w * (~pos & (y == 1))); tn = np.sum(w * (~pos & (y == 0)))
        out.update({
            "Độ nhạy": tp / (tp + fn), "Độ đặc hiệu": tn / (tn + fp),
            "PPV": tp / (tp + fp) if tp + fp > 0 else np.nan, "NPV": tn / (tn + fn) if tn + fn > 0 else np.nan,
            "FN/1000": 1000 * fn / w.sum(), "FP/1000": 1000 * fp / w.sum(),
        })
    return out


def calibration_slope_intercept(y, p, w) -> tuple[float, float]:
    """Hồi quy logistic có trọng số y ~ logit(p): độ dốc (mục tiêu 1) và hệ số chặn với offset (mục tiêu 0)."""
    import statsmodels.api as sm
    lp = np.log(p / (1 - p))
    fam = sm.families.Binomial()
    slope = sm.GLM(y, sm.add_constant(lp), family=fam, var_weights=w / np.mean(w)).fit().params[1]
    intercept = sm.GLM(y, np.ones_like(lp), family=fam, offset=lp, var_weights=w / np.mean(w)).fit().params[0]
    return float(slope), float(intercept)
