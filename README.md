# Hồi quy logistic đánh giá yếu tố nguy cơ và khoảng trống chẩn đoán Hội chứng khô mắt (KNHANES 2012)

Dự án học phần **Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh** · Đại học Bách khoa Hà Nội
Lớp 173852 · Nhóm 14 · Thành viên: TV1, TV2 (mã trong [`project.yml`](project.yml); họ tên và MSSV chỉ ghi trên bản in)

> Phiên bản: v1.0.0 · Ngôn ngữ: Python 3.13 · Toàn bộ kết quả chạy lại được bằng `python run_all.py` (seed = 42).

---

## 1. Mục tiêu dự án (Objectives)

Hội chứng khô mắt (dry eye disease, DED) là bệnh bề mặt nhãn cầu phổ biến. Khảo sát quốc gia KNHANES 2012 hỏi riêng hai câu: *đã từng được bác sĩ
chẩn đoán khô mắt* (`E_DES_dg`) và *thường xuyên có triệu chứng khô mắt* (`E_DES_ds`). Vì chẩn đoán phụ thuộc vào việc người bệnh có đi khám hay không,
chỉ dùng tỷ lệ "được chẩn đoán" có thể đánh giá thấp gánh nặng bệnh.

**Câu hỏi nghiên cứu chính**

1. Tỷ lệ hiện mắc khô mắt có trọng số ở người trưởng thành Hàn Quốc là bao nhiêu, và có khoảng trống giữa *có triệu chứng* và *được chẩn đoán* không? (H1)
2. Giới tính, tuổi (H2), học vấn, thu nhập (H3), tiền sử phẫu thuật mắt, tiền sử gia đình và phơi nắng (H4) có liên quan độc lập đến khô mắt không?
3. Những yếu tố nào chỉ liên quan đến *được chẩn đoán* mà không liên quan đến *có triệu chứng* (dấu hiệu của khác biệt tiếp cận khám)?

Chi tiết: [`docs/01_CLINICAL_QUESTION_TEMPLATE.md`](docs/01_CLINICAL_QUESTION_TEMPLATE.md).

**Kết quả chính** (mọi con số đều có trong [`claims/CLAIM_REGISTER.md`](claims/CLAIM_REGISTER.md) kèm tệp bằng chứng):

| Chỉ số | Kết quả (KTC 95%) |
|---|---|
| Tỷ lệ được bác sĩ chẩn đoán | 11,4% (10,2–12,7) |
| Tỷ lệ có triệu chứng | 19,5% (17,8–21,4) |
| Chẩn đoán HOẶC triệu chứng | 21,1% (19,5–22,9) |
| Người có triệu chứng nhưng chưa từng được chẩn đoán | 49,7% (44,7–54,6) số người có triệu chứng |
| Nữ so với nam (MH3) | aOR 2,64 (2,13–3,26) |
| Từng phẫu thuật mắt (MH3) | aOR 1,88 (1,52–2,31) |
| Học vấn đại học trở lên: chẩn đoán (MH1) / triệu chứng (MH2) | aOR 2,09 (1,34–3,24) / 1,19 (0,81–1,74) |
| AUROC của MH3 (bootstrap theo cụm) | 0,662 (0,641–0,684); hiệu chỉnh lạc quan 0,650 |

## 2. Mô tả dữ liệu (Dataset Description)

| Mục | Nội dung |
|---|---|
| Nguồn | Korea National Health and Nutrition Examination Survey (KNHANES) V-3, năm 2012, phân hệ khám mắt `hn12_eye.sav`, do Cơ quan Kiểm soát và Phòng ngừa Dịch bệnh Hàn Quốc (KDCA) công bố. Mô tả khảo sát: Kweon và cs., 2014, doi:[10.1093/ije/dyt228](https://doi.org/10.1093/ije/dyt228) |
| Thiết kế | Chọn mẫu xác suất phân tầng nhiều giai đoạn theo cụm: 25 tầng (`kstrata`), 192 cụm (`psu`), trọng số khảo sát + khám `wt_itvex` |
| Cỡ mẫu | Tệp gốc 7.444 người × 190 biến → tệp phân tích **5.990 người ≥ 19 tuổi × 27 biến** (3.247 hộ). Mô hình đa biến: n = 5.341 (MH1), 5.329 (MH2, MH3) |
| Biến kết cục | `E_DES_dg` (được bác sĩ chẩn đoán), `E_DES_ds` (có triệu chứng), `khomat_cd_hoac_tc` (gộp), `khomat_4nhom` (4 kiểu hình) |
| Biến độc lập | `sex`, `nhom_tuoi`, `edu`, `ho_incm`, `E_Q_SUN`, `E_PEO`, `E_Q_FAM` (+ `town_t`, `occp` trong phân tích độ nhạy) |
| Từ điển dữ liệu | [`data/dictionary/DATA_DICTIONARY.md`](data/dictionary/DATA_DICTIONARY.md), `codebook_2012.xlsx` |
| Cấp phép | Dữ liệu sử dụng công cộng của KDCA, đã ẩn danh; chỉ dùng cho nghiên cứu/thống kê, cấm tái định danh, phải trích dẫn nguồn KNHANES/KDCA. **Tệp `.sav` gốc không được phân phối lại** trong repo (xem [`data/README.md`](data/README.md)). Mã nguồn: giấy phép MIT ([`LICENSE`](LICENSE)) |

## 3. Quy trình làm việc (Workflow)

```mermaid
flowchart LR
  A["hn12_eye.sav (KDCA)<br/>7.444 × 190"] -->|"đọc, sửa font, lọc ≥19 tuổi,<br/>mã 8/9 → trống (báo cáo mục III)"| B["du_lieu_kho_mat_phan_tich_2012.csv<br/>5.990 × 27"]
  B --> N1["01_cleaning<br/>kiểm tra codebook, miền giá trị,<br/>thiết kế mẫu, dữ liệu thiếu"]
  N1 --> N2["02_eda<br/>tỷ lệ có trọng số,<br/>khoảng trống chẩn đoán"]
  N2 --> N3["03_inference<br/>lực kiểm định, Wald F,<br/>MH1–MH3, độ nhạy, MH4"]
  N3 --> N4["04_model_evaluation<br/>AUROC, hiệu chuẩn,<br/>FN/FP, bootstrap"]
  N4 --> N5["05_subgroup_fairness<br/>hiệu năng theo giới,<br/>tuổi, vùng, thu nhập"]
  N5 --> R["reports/tables, reports/figures<br/>→ claims/ → báo cáo cuối kỳ"]
```

| Bước | Tệp | Đầu ra chính |
|---|---|---|
| 1 | `notebooks/01_cleaning.ipynb` | `reports/tables/01_*.csv`, `data/raw/du_lieu_mo_hinh_2012.csv` (không commit) |
| 2 | `notebooks/02_eda.ipynb` | Bảng 1, tỷ lệ hiện mắc (`02_*.csv`), Hình 1–3 |
| 3 | `notebooks/03_inference.ipynb` | Lực kiểm định, OR thô, aOR 3 mô hình, độ nhạy, MH4 (`03_*.csv`), Hình 4 |
| 4 | `notebooks/04_model_evaluation.ipynb` | AUROC/AUPRC/Brier + KTC, hiệu chuẩn, bảng ngưỡng FN/FP (`04_*.csv`), Hình 5 |
| 5 | `notebooks/05_subgroup_fairness.ipynb` | Hiệu năng theo phân nhóm (`05_*.csv`), Hình 6 |

Thư viện dùng chung: `src/khomat/` (`survey.py`: ước lượng mẫu phức hợp bằng tuyến tính hóa Taylor, tương đương gói R `survey`;
`variables.py`: định nghĩa biến đã khóa trong SAP; `evaluation.py`: chỉ số có trọng số và bootstrap theo cụm).

Cấu trúc thư mục:

```
docs/        8 biểu mẫu 01–08 + AI_USAGE_DECLARATION.md + hướng dẫn GitHub
data/        raw/ (chỉ trên máy nhóm, không commit), processed/ (dữ liệu mô phỏng), scripts/ (sinh dữ liệu mô phỏng), dictionary/
notebooks/   01_cleaning → 02_eda → 03_inference → 04_model_evaluation → 05_subgroup_fairness
prompts/     nhật ký prompt AI kèm lý do sử dụng
claims/      sổ đăng ký tuyên bố khoa học (mỗi kết luận → tệp bằng chứng + p/KTC)
reports/     final_report.md, progress/, slides/, poster/, case study, tables/, figures/
releases/    ghi chú phát hành, CHANGELOG, script đóng gói
src/khomat/  mã Python dùng chung cho notebook
```

## 4. Hướng dẫn cài đặt & thực thi (Setup Instructions)

**Dữ liệu.** Dữ liệu KNHANES cấp cá nhân không có trong repo (phải đăng ký với KDCA, xem [`data/README.md`](data/README.md)).
- Người chấm/người ngoài nhóm: không cần làm gì thêm. Notebook tự chạy trên dữ liệu **mô phỏng** `data/processed/du_lieu_mo_phong_2012.csv`
  và ghi kết quả vào `reports/mo_phong/` để chứng minh mã chạy được từ đầu. Các con số trong báo cáo lấy từ `reports/tables/` (chạy trên dữ liệu thật).
- Thành viên nhóm: đặt `hn12_eye.sav` vào `data/raw/`, chạy `scripts/doc_du_lieu.py` → `scripts/lam_sach_du_lieu.py` → `scripts/chot_du_lieu_moi.py`
  để tạo `data/raw/du_lieu_kho_mat_phan_tich_2012.csv`; khi đó notebook chạy trên dữ liệu thật và ghi vào `reports/tables/`, `reports/figures/`.

Cách nhanh nhất (theo mẫu học phần):

```bash
python run.py setup     # tạo .venv và cài requirements.txt
python run.py data      # sinh dữ liệu mô phỏng (data/scripts/)
python run.py analysis  # chạy 5 notebook
python run.py check M4  # kiểm tra theo mốc M4
```

Hoặc cài và chạy thủ công:

Yêu cầu: **Python ≥ 3.12** (đã kiểm tra 3.13.18), khoảng 2 phút chạy trên máy thường. Danh sách thư viện có ghim phiên bản: [`requirements.txt`](requirements.txt)
(hoặc [`environment.yml`](environment.yml) cho conda).

```bash
git clone <URL repo của nhóm>
cd bsds-173852-nhom14

# Cách 1: venv
python3.13 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Cách 2: conda
conda env create -f environment.yml && conda activate khomat-knhanes2012

# Chạy toàn bộ pipeline (01 → 05), ghi đè reports/tables và reports/figures
python run_all.py                  # hoặc: make all

# Hoặc chạy từng bước
jupyter nbconvert --to notebook --execute --inplace notebooks/01_cleaning.ipynb
jupyter nbconvert --to notebook --execute --inplace notebooks/02_eda.ipynb
jupyter nbconvert --to notebook --execute --inplace notebooks/03_inference.ipynb
jupyter nbconvert --to notebook --execute --inplace notebooks/04_model_evaluation.ipynb
jupyter nbconvert --to notebook --execute --inplace notebooks/05_subgroup_fairness.ipynb
```

Các notebook tự kiểm tra (`assert`) rằng: tên cột khớp từ điển dữ liệu, không có mã lạ, thiết kế có 25 tầng / 192 cụm / df = 167,
và (khi chạy trên dữ liệu thật) tỷ lệ + OR tái lập khớp với bảng nhóm đã nộp (`reports/tables/ban_goc_nhom/`). Nếu một `assert` lỗi, pipeline dừng lại.
GitHub Actions (`.github/workflows/reproduce.yml`) chạy lại toàn bộ pipeline ở mỗi Pull Request.

## 5. Giới hạn của nghiên cứu (Limitations)

- **Thiết kế cắt ngang một năm**: chỉ nói về mối liên quan, không suy ra nhân quả (ví dụ phẫu thuật mắt có thể là hệ quả của bệnh mắt khác đi kèm khô mắt).
- **Đo lường kết cục bằng tự khai**: một câu hỏi có/không, không có xét nghiệm khách quan (Schirmer, TBUT, nhuộm giác mạc) hay thang điểm OSDI; tiêu chuẩn chẩn đoán của bác sĩ không rõ. Có nguy cơ phân loại sai.
- **Thiên lệch phát hiện**: "được chẩn đoán" phụ thuộc vào tiếp cận dịch vụ y tế; vì vậy MH1 phản ánh cả bệnh và khả năng đi khám.
- **Thiếu biến gây nhiễu quan trọng**: thời gian dùng màn hình, kính áp tròng, bệnh tuyến giáp, hội chứng Sjögren, thuốc, căng thẳng, ô nhiễm không khí không có trong tệp phân tích.
- **Dữ liệu thiếu**: phân tích complete-case (mất 11% ở mô hình đa biến); giả định MAR, chưa làm điền khuyết nhiều lần.
- **Đánh giá mô hình chỉ là kiểm định nội bộ**: AUROC ~0,66 là mức phân biệt khiêm tốn; chưa có dữ liệu kiểm định ngoài; không dùng để sàng lọc cá nhân.
- **Phạm vi áp dụng**: người trưởng thành Hàn Quốc năm 2012; khái quát hóa sang Việt Nam hay thời điểm hiện tại (sử dụng thiết bị số nhiều hơn) cần thận trọng.

---

Trích dẫn dữ liệu: *Korea Disease Control and Prevention Agency. Korea National Health and Nutrition Examination Survey (KNHANES V-3), 2012.*
Sản phẩm của nhóm: dữ liệu đã làm sạch và chốt, từ điển biến, codebook, 8 script xử lý và phân tích trong `scripts/`, 5 notebook, bảng biểu và đồ thị gốc (`reports/tables/ban_goc_nhom/`), báo cáo tổng hợp và slide tuần 8.

Khai báo sử dụng AI: [`docs/AI_USAGE_DECLARATION.md`](docs/AI_USAGE_DECLARATION.md). Phần AI hỗ trợ được ghi theo từng sản phẩm ở mục 2 của tệp này.
