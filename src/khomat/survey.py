"""Ước lượng theo thiết kế mẫu phức hợp (tầng + cụm + trọng số) bằng tuyến tính hóa Taylor.

Mục tiêu: cho kết quả tương đương gói R `survey` (svymean, svyciprop(method="logit"), svyglm
với family=quasibinomial) mà không cần cài R. Phân tích theo miền con (domain/subpopulation):
quan sát bị loại khỏi một phân tích KHÔNG bị xóa khỏi thiết kế mà chỉ đóng góp 0 vào tổng điểm,
nên số tầng/cụm và bậc tự do thiết kế giữ nguyên (df = số cụm - số tầng = 167).
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd
from scipy import stats


@dataclass
class SurveyDesign:
    data: pd.DataFrame
    weight: str = "wt_itvex"
    strata: str = "kstrata"
    cluster: str = "psu"
    _strata_codes: np.ndarray = field(init=False, repr=False)
    _psu_codes: np.ndarray = field(init=False, repr=False)

    def __post_init__(self):
        d = self.data
        if d[[self.weight, self.strata, self.cluster]].isna().any().any():
            raise ValueError("Biến thiết kế mẫu có giá trị thiếu")
        self._strata_codes = pd.factorize(d[self.strata])[0]
        # cụm lồng trong tầng
        self._psu_codes = pd.factorize(d[self.strata].astype(str) + "|" + d[self.cluster].astype(str))[0]

    @property
    def n_strata(self) -> int:
        return int(self._strata_codes.max() + 1)

    @property
    def n_psu(self) -> int:
        return int(self._psu_codes.max() + 1)

    @property
    def df(self) -> int:
        """Bậc tự do thiết kế = số cụm - số tầng."""
        return self.n_psu - self.n_strata

    @property
    def w(self) -> np.ndarray:
        return self.data[self.weight].to_numpy(dtype=float)

    def vcov_from_scores(self, scores: np.ndarray) -> np.ndarray:
        """Ma trận hiệp phương sai của tổng các điểm (scores, n x k) theo công thức
        with-replacement: sum_h n_h/(n_h-1) sum_j (z_hj - zbar_h)(z_hj - zbar_h)'."""
        scores = np.asarray(scores, dtype=float)
        if scores.ndim == 1:
            scores = scores[:, None]
        k = scores.shape[1]
        psu_tot = np.zeros((self.n_psu, k))
        np.add.at(psu_tot, self._psu_codes, scores)
        psu_stratum = np.zeros(self.n_psu, dtype=int)
        psu_stratum[self._psu_codes] = self._strata_codes
        V = np.zeros((k, k))
        for h in range(self.n_strata):
            z = psu_tot[psu_stratum == h]
            nh = z.shape[0]
            if nh < 2:
                raise ValueError("Tầng chỉ có 1 cụm: không ước lượng được phương sai")
            zc = z - z.mean(axis=0)
            V += nh / (nh - 1) * zc.T @ zc
        return V

    def kish_deff(self) -> float:
        w = self.w
        return float(len(w) * np.sum(w**2) / np.sum(w) ** 2)


def _tcrit(df: int, level: float = 0.95) -> float:
    return float(stats.t.ppf(1 - (1 - level) / 2, df))


def svy_mean(design: SurveyDesign, y: pd.Series | np.ndarray, domain: np.ndarray | None = None) -> dict:
    """Trung bình có trọng số (ước lượng tỷ số) và sai số chuẩn tuyến tính hóa."""
    y = np.asarray(y, dtype=float)
    ok = ~np.isnan(y)
    if domain is not None:
        ok &= np.asarray(domain, dtype=bool)
    w = np.where(ok, design.w, 0.0)
    yy = np.where(ok, y, 0.0)
    W = w.sum()
    m = (w * yy).sum() / W
    z = w * (yy - m) / W  # điểm ảnh hưởng của ước lượng tỷ số
    se = float(np.sqrt(design.vcov_from_scores(z)[0, 0]))
    return {"estimate": float(m), "se": se, "n": int(ok.sum())}


def svy_prop(design: SurveyDesign, y, domain=None, level: float = 0.95) -> dict:
    """Tỷ lệ có trọng số + KTC trên thang logit (giống svyciprop(method='logit') của R)."""
    r = svy_mean(design, y, domain)
    p, se = r["estimate"], r["se"]
    t = _tcrit(design.df, level)
    lp = np.log(p / (1 - p))
    se_l = se / (p * (1 - p))
    r.update(lower=float(1 / (1 + np.exp(-(lp - t * se_l)))), upper=float(1 / (1 + np.exp(-(lp + t * se_l)))))
    return r


@dataclass
class SvyLogitResult:
    params: pd.Series
    vcov: pd.DataFrame
    df: int
    n: int
    design_df_note: str = ""

    @property
    def se(self) -> pd.Series:
        return pd.Series(np.sqrt(np.diag(self.vcov.values)), index=self.params.index)

    def summary(self, level: float = 0.95) -> pd.DataFrame:
        t = _tcrit(self.df, level)
        tstat = self.params / self.se
        p = 2 * stats.t.sf(np.abs(tstat), self.df)
        return pd.DataFrame({
            "beta": self.params, "se": self.se,
            "OR": np.exp(self.params),
            "ci_low": np.exp(self.params - t * self.se),
            "ci_high": np.exp(self.params + t * self.se),
            "t": tstat, "p": p,
        })

    def wald_test(self, terms: list[str]) -> dict:
        """Kiểm định Wald F hiệu chỉnh thiết kế (dạng Stata 'adjusted Wald'):
        F = (d - k + 1)/(d k) * W, với bậc tự do (k, d - k + 1)."""
        b = self.params[terms].values
        V = self.vcov.loc[terms, terms].values
        W = float(b @ np.linalg.solve(V, b))
        k, d = len(terms), self.df
        F = (d - k + 1) / (d * k) * W
        df2 = d - k + 1
        return {"F": F, "df1": k, "df2": df2, "p": float(stats.f.sf(F, k, df2))}

    def predict(self, X: pd.DataFrame) -> np.ndarray:
        eta = X[self.params.index].to_numpy(dtype=float) @ self.params.values
        return 1 / (1 + np.exp(-eta))


def svy_logit(design: SurveyDesign, y: pd.Series, X: pd.DataFrame, max_iter: int = 100,
              tol: float = 1e-10, compute_vcov: bool = True) -> SvyLogitResult:
    """Hồi quy logistic có trọng số (pseudo-ML, IRLS) với phương sai sandwich theo thiết kế.

    y, X phải cùng chỉ số với design.data; hàng có NaN ở y hoặc X bị loại khỏi miền phân tích
    (complete-case) nhưng vẫn giữ trong thiết kế khi tính phương sai."""
    Xv = X.to_numpy(dtype=float)
    yv = np.asarray(y, dtype=float)
    ok = ~np.isnan(yv) & ~np.isnan(Xv).any(axis=1)
    w = np.where(ok, design.w, 0.0)
    Xo = np.where(ok[:, None], Xv, 0.0)
    yo = np.where(ok, yv, 0.0)
    beta = np.zeros(Xv.shape[1])
    for _ in range(max_iter):
        mu = 1 / (1 + np.exp(-(Xo @ beta)))
        Wd = w * mu * (1 - mu)
        H = Xo.T @ (Xo * Wd[:, None])
        g = Xo.T @ (w * (yo - mu))
        step = np.linalg.solve(H, g)
        beta = beta + step
        if np.max(np.abs(step)) < tol:
            break
    else:
        raise RuntimeError("IRLS không hội tụ")
    mu = 1 / (1 + np.exp(-(Xo @ beta)))
    Wd = w * mu * (1 - mu)
    A = Xo.T @ (Xo * Wd[:, None])
    Ainv = np.linalg.inv(A)
    if compute_vcov:
        scores = Xo * (w * (yo - mu))[:, None]
        V = Ainv @ design.vcov_from_scores(scores) @ Ainv
    else:  # chỉ cần hệ số (ví dụ khi khớp lại trong bootstrap)
        V = np.full_like(Ainv, np.nan)
    cols = list(X.columns)
    return SvyLogitResult(params=pd.Series(beta, index=cols), vcov=pd.DataFrame(V, index=cols, columns=cols),
                          df=design.df, n=int(ok.sum()))
