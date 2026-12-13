# 04. Kế hoạch đảm bảo tính tái lập (Reproducibility Plan)

## 1. Quản lý kho lưu trữ & phiên bản

### 1.1 Nhánh (branch)

| Nhánh | Mục đích | Quy tắc |
|---|---|---|
| `main` | Phiên bản ổn định, luôn chạy được `python run_all.py` | **Được bảo vệ**: không push trực tiếp; chỉ merge qua Pull Request có ≥ 1 review và CI xanh |
| `feat/<so-issue>-<mo-ta-ngan>` | Tính năng / phân tích mới | Ví dụ `feat/12-bootstrap-auc` |
| `fix/<so-issue>-<mo-ta>` | Sửa lỗi | Ví dụ `fix/15-luu-do-n5160` |
| `docs/<so-issue>-<mo-ta>` | Chỉ sửa tài liệu | Ví dụ `docs/20-sap` |

### 1.2 Quy tắc commit (Conventional Commits, tiếng Việt)

```
<loại>(<phạm vi>): <mô tả ngắn, thì hiện tại>

feat(inference): thêm phân tích độ nhạy cắt trọng số P99
fix(cleaning): sửa số ca dg=0 & ds thiếu từ 15 thành 14
docs(sap): khóa danh sách biến độc lập
```

Loại: `feat`, `fix`, `docs`, `data`, `refactor`, `test`, `chore`. Mỗi commit gắn số Issue (`Closes #12`) khi phù hợp.

### 1.3 Môi trường

- **Python 3.13**, phiên bản thư viện ghim trong `requirements.txt`; conda: `environment.yml`.
- Tạo môi trường sạch: `python3.13 -m venv .venv && pip install -r requirements.txt` (xem README mục 4).
- Không dùng Docker ở v1.0.0 vì pipeline thuần Python, chạy ~2 phút; có thể bổ sung `Dockerfile` ở v2.0.
- GitHub Actions `.github/workflows/reproduce.yml` cài môi trường sạch và chạy lại toàn bộ pipeline ở mỗi PR: đây là phép thử "chạy trên máy sạch".

## 2. Siêu dữ liệu & Từ điển dữ liệu

Từ điển dữ liệu đầy đủ (27 biến): [`data/dictionary/DATA_DICTIONARY.md`](../data/dictionary/DATA_DICTIONARY.md). Trích các biến dùng trong mô hình:

| Tên biến | Mô tả ý nghĩa y sinh | Kiểu dữ liệu | Đơn vị | Khoảng giá trị hợp lệ |
|---|---|---|---|---|
| `E_DES_dg` | Đã từng được bác sĩ chẩn đoán khô mắt | Nominal (nhị phân) | — | 0 = Không, 1 = Có |
| `E_DES_ds` | Thường xuyên có triệu chứng khô mắt (tự khai) | Nominal (nhị phân) | — | 0, 1 |
| `khomat_cd_hoac_tc` | Khô mắt gộp: chẩn đoán HOẶC triệu chứng | Nominal (nhị phân) | — | 0, 1 |
| `khomat_4nhom` | Kiểu hình: không / chỉ triệu chứng / chỉ chẩn đoán / cả hai | Nominal | — | 0–3 |
| `sex` | Giới tính sinh học | Nominal | — | 1 = Nam, 2 = Nữ |
| `age` | Tuổi tròn | Continuous | năm | 19–80 (80 = trần) |
| `nhom_tuoi` | Nhóm tuổi thập kỷ | Ordinal | — | 1–6 (19–29 … 70+) |
| `edu` | Học vấn | Ordinal | — | 1–4 |
| `ho_incm` | Tứ phân vị thu nhập hộ | Ordinal | — | 1–4 |
| `E_Q_SUN` | Thời gian tiếp xúc ánh nắng mỗi ngày | Ordinal | giờ/ngày (phân nhóm) | 1 = < 2; 2 = 2–< 5; 3 = ≥ 5 |
| `E_PEO` | Từng phẫu thuật mắt | Nominal (nhị phân) | — | 0, 1 |
| `E_Q_FAM` | Gia đình có người mắc bệnh mắt | Nominal (nhị phân) | — | 0, 1 |
| `kstrata`, `psu`, `wt_itvex` | Tầng, cụm, trọng số khảo sát + khám | Thiết kế mẫu | người (trọng số) | 25 tầng; 192 cụm; > 0 |

Notebook 01 kiểm tra tự động tên cột trong dữ liệu khớp từ điển (`assert`).

## 3. Hướng dẫn thực thi (Execution Pipeline)

```
python run_all.py
  └─ notebooks/01_cleaning.ipynb          (~4 giây)
  └─ notebooks/02_eda.ipynb               (~5 giây)
  └─ notebooks/03_inference.ipynb         (~5 giây)
  └─ notebooks/04_model_evaluation.ipynb  (~55 giây, bootstrap B = 500)
  └─ notebooks/05_subgroup_fairness.ipynb (~35 giây, bootstrap B = 500)
```

- **Hạt giống ngẫu nhiên**: `RANDOM_SEED = 42` trong `src/khomat/variables.py`; mọi notebook gọi `random.seed(42)`, `np.random.seed(42)`, và bootstrap dùng `np.random.default_rng(42)`.
- **Tự kiểm tra kết quả**: notebook 02 và 03 so sánh với kết quả nhóm đã nộp (`reports/tables/ban_goc_nhom/`) và dừng nếu lệch quá 0,1 điểm % (tỷ lệ) hoặc 0,01 (OR).
  Lần chạy ngày 13/12/2026: 27/27 tỷ lệ khớp hoàn toàn; 32/32 OR khớp hoàn toàn (sai lệch p < 1e-14).
- **Đường dẫn**: notebook tự tìm thư mục gốc (nơi có `requirements.txt`), không dùng đường dẫn tuyệt đối.
- **Dữ liệu gốc**: nếu đặt `hn12_eye.sav` vào `data/raw/`, notebook 01 sẽ chạy thêm bước tái tạo từ dữ liệu thô.

## 4. Kiểm soát chất lượng

| Hạng mục | Cách thực hiện |
|---|---|
| Review mã | Mỗi PR ≥ 1 người review theo checklist trong `.github/PULL_REQUEST_TEMPLATE.md` |
| Chạy lại tự động | GitHub Actions chạy `python run_all.py` |
| Không lộ bí mật | Không có API key/mật khẩu trong mã; `.gitignore` chặn `.env`, tệp `.sav` |
| Đóng băng phiên bản | Tag `v1.0.0` + GitHub Release kèm gói zip (xem `releases/README.md`) |
