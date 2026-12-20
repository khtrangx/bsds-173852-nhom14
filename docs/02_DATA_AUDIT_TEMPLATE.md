# 02. Kiểm toán dữ liệu (Data Audit)

Mọi con số ở đây được sinh tự động bởi `notebooks/01_cleaning.ipynb` (bảng `reports/tables/01_*.csv`), trừ dòng tệp gốc `.sav` lấy từ báo cáo tổng hợp của nhóm.

## 1. Danh mục dữ liệu (Dataset Inventory)

| Tệp | Định dạng | Dung lượng | N (dòng) | p (cột) | Vị trí | Ghi chú |
|---|---|---|---|---|---|---|
| `hn12_eye.sav` | SPSS nhị phân | `[NHÓM ĐIỀN]` | 7.444 | 190 | Không có trong repo | Dữ liệu gốc KDCA, không phân phối lại |
| `du_lieu_kho_mat_phan_tich_2012.csv` | CSV UTF-8 BOM | 813 KB | 5.990 | 27 | `data/raw/` (chỉ trên máy nhóm) | Tệp phân tích chính (≥ 19 tuổi) |
| `du_lieu_mo_hinh_2012.csv` | CSV UTF-8 BOM | ~850 KB | 5.990 | 30 | `data/raw/` (chỉ trên máy nhóm) | Thêm 3 cờ complete-case (notebook 01 sinh ra) |
| `du_lieu_mo_phong_2012.csv` | CSV UTF-8 BOM | ~800 KB | 5.990 | 27 | `data/processed/` (trên GitHub) | Dữ liệu **mô phỏng** cùng cấu trúc, sinh bởi `data/scripts/01_tao_du_lieu_mo_phong.py`, CC0; chỉ để chạy lại mã |
| `codebook_bien_2012.csv` | CSV | 10 KB | 27 | 19 | `data/dictionary/` | Từ điển biến kèm thống kê mô tả |
| `codebook_gia_tri_2012.csv` | CSV | 7 KB | 102 | 7 | `data/dictionary/` | Tần số từng mã giá trị |
| `codebook_2012.xlsx` | Excel | 18 KB | 3 sheet | — | `data/dictionary/` | Bản Excel của codebook |
| `DATA_DICTIONARY.md` | Markdown | — | 27 biến | — | `data/dictionary/` | Từ điển theo mẫu học phần |

## 2. Nguồn gốc & Cấp phép (Provenance & Licensing)

| Mục | Nội dung |
|---|---|
| Đơn vị thu thập | Korea Disease Control and Prevention Agency (KDCA, trước đây là KCDC) |
| Chương trình | KNHANES chu kỳ V, năm thứ 3 (2012); phân hệ khám mắt do bác sĩ nhãn khoa thực hiện |
| Thiết kế | Mẫu xác suất phân tầng nhiều giai đoạn theo cụm, 192 PSU/năm, khoảng 20 hộ mỗi PSU (Kweon và cs., 2014, doi:10.1093/ije/dyt228) |
| Cách truy cập | Tải miễn phí từ cổng KNHANES của KDCA sau khi đăng ký tài khoản và đồng ý điều khoản sử dụng (xem `data/README.md`) |
| Giấy phép | Dữ liệu sử dụng công cộng (public-use), không phải CC-BY: chỉ dùng cho nghiên cứu/thống kê, cấm tái định danh, không phân phối lại tệp gốc, phải trích dẫn KNHANES/KDCA |
| Ẩn danh hóa | Đã loại tên, số định danh, địa chỉ. Còn lại: `ID` (10 ký tự), `ID_fam`, mã PSU, tỉnh/thành (16), tuổi (trần 80) |
| Mã nguồn tiền xử lý | `doc_du_lieu.py`, `sua_font_csv.py`, `lam_sach_du_lieu.py`, `chot_du_lieu_moi.py`, `tao_codebook.py` (của nhóm, mô tả trong báo cáo mục III). Các tệp này nằm trong `scripts/` và ghi kết quả vào `data/raw/` (không commit). Notebook 01 có hàm `tai_tao_tu_sav()` tái hiện các bước này |

## 3. Đánh giá FAIR

| Nguyên tắc | Đánh giá | Mức |
|---|---|---|
| **Findable** | KNHANES có trang chính thức, mô tả trong bài "Data Resource Profile" có DOI; nhưng **tệp dữ liệu năm 2012 không có DOI riêng** hay định danh bền vững | Một phần |
| **Accessible** | Truy cập qua web HTTPS sau đăng ký, miễn phí; giao thức chuẩn nhưng cần tài khoản và đồng ý điều khoản | Một phần (có kiểm soát) |
| **Interoperable** | Bản gốc là SPSS/SAS (độc quyền, nhãn tiếng Hàn mã CP949). Nhóm đã chuyển sang **CSV UTF-8** với codebook song ngữ Việt–Hàn | Tốt (sau chuyển đổi) |
| **Reusable** | Có hướng dẫn sử dụng gốc của KDCA; repo bổ sung codebook, từ điển dữ liệu, quy tắc làm sạch và notebook tái lập. Giấy phép hạn chế phân phối lại làm giảm khả năng tái sử dụng | Khá |

Tham chiếu nguyên tắc FAIR: Wilkinson và cs., 2016, doi:10.1038/sdata.2016.18.

## 4. Chất lượng & Dữ liệu khuyết (Quality & Missingness)

### 4.1 Kiểm tra cấu trúc và tính toàn vẹn (notebook 01, mục 1–5)

| Kiểm tra | Kết quả |
|---|---|
| Tên cột khớp từ điển dữ liệu | 27/27 khớp, đúng thứ tự; N hợp lệ từng biến khớp codebook |
| Dòng trùng / ID trùng | 0 / 0 |
| `ID_fam` = 8 ký tự đầu của `ID`; `psu` = 4 ký tự đầu | Đúng cho 5.990/5.990 dòng |
| Mã ngoài miền hợp lệ (20 biến phân loại) | 0 mã lạ (`01_kiem_tra_mien_gia_tri.csv`) |
| Biến tạo thêm (`khomat_cd_hoac_tc`, `khomat_4nhom`, `nhom_tuoi`) | Tái tạo từ biến gốc và khớp 100% |
| Tuổi | 19–80; 204 người ở tuổi trần 80 (gộp ≥ 80 để ẩn danh) |
| Thiết kế mẫu | 25 tầng, 192 cụm, 2–24 cụm/tầng (không có tầng 1 cụm), df = 167 |
| Trọng số | 75,66 – 45.812,38; tổng 39.621.218 (≈ dân số ≥ 19 tuổi); Kish DEFF = 1,654 → cỡ mẫu hiệu dụng ≈ 3.621 |

### 4.2 Tỷ lệ thiếu theo biến (`01_du_lieu_thieu.csv`)

| Biến | N thiếu | % | Biến | N thiếu | % |
|---|---|---|---|---|---|
| E_VS_MYO / HYPER / AST | 471 | 7,9 | E_DES_dg | 292 | 4,9 |
| occp | 403 | 6,7 | E_PEO | 291 | 4,9 |
| edu | 398 | 6,6 | E_Q_SUN | 139 | 2,3 |
| E_VS_TY | 323 | 5,4 | E_Q_EX, E_Q_FAM | 132 | 2,2 |
| E_DES_ds, khomat_cd_hoac_tc | 306 | 5,1 | incm, ho_incm | 99 | 1,7 |

Các biến định danh, nhân khẩu cơ bản, thiết kế mẫu: 0% thiếu.

### 4.3 Cơ chế thiếu

- **Không phải MCAR**: tỷ lệ thiếu kết cục khác nhau theo tuổi (3,8% ở 19–29; 7,3% ở 30–39; 2,7% ở 60–69). Hồi quy có trọng số cho thấy nhóm 30–39 tuổi có OR thiếu = 2,18 (1,38–3,44) so với 19–29; giới không liên quan (OR 0,91; p = 0,50) (`01_co_che_thieu_ket_cuc.csv`).
- **Giả định làm việc: MAR** có điều kiện theo tuổi và giới (đã có trong mô hình). Thiếu ở `edu`, `occp` tập trung ở người ≥ 70 tuổi (theo codebook).
- **Có thể MNAR**: người có triệu chứng mắt có thể trả lời khác người không có; không kiểm chứng được bằng dữ liệu hiện có.
- **Xử lý**: không điền khuyết biến kết cục; complete-case cho mô hình đa biến (mất 11% so với 5.990; 6% so với người có kết cục). Điền khuyết nhiều lần là phân tích độ nhạy đề xuất cho phiên bản sau.

### 4.4 Ngoại lai và lỗi đo

- Biến liên tục duy nhất là tuổi (trần 80) và trọng số; trọng số lệch phải nhưng là thiết kế, không phải lỗi. Phân tích độ nhạy S4 cắt trọng số ở P99: kết quả gần như không đổi.
- `E_VS_*` là biến KNHANES tạo sẵn từ khúc xạ tự động; ngưỡng định nghĩa không nêu trong tài liệu, nên chỉ dùng mô tả.
- 16 ca bất đối xứng thông tin giữa `E_DES_dg` và `E_DES_ds`: 14 ca dg = 0 & ds thiếu, 1 ca dg thiếu & ds = 0 (gán kết cục gộp = thiếu), 1 ca dg = 1 & ds thiếu (gán = 1 theo quy tắc HOẶC).

### 4.5 Sai lệch phát hiện khi kiểm toán so với báo cáo/slide cũ

| Nội dung trong báo cáo/slide | Kết quả kiểm toán | Việc cần làm |
|---|---|---|
| "n = 5.160 (86,14%) đủ kết cục + 11 hiệp biến" | Mô hình chỉ có 7 biến độc lập; complete-case thật là 5.341 (MH1) và 5.329 (MH2, MH3), khớp các bảng hồi quy | Sửa lưu đồ ở báo cáo mục 3.1, 3.4 và slide 8–9 |
| "15 ca có E_DES_dg = 0 nhưng thiếu E_DES_ds" | Dữ liệu có 14 ca | Sửa báo cáo mục 3.3 |
| Đoạn diễn giải mục 7.2: "33,6% so với 19,4%; OR thô = 2,10" và "25,4%; OR 1,36" | Bảng và notebook cho 32,4% và OR 1,99; 25,1% và OR 1,34 | Sửa câu chữ cho khớp bảng |
| Wald F nhóm tuổi đơn biến "F(5,163) = 2,76; p = 0,020" | Tái lập: F(5,163) = 2,69; p = 0,023 (công thức Wald F hiệu chỉnh) | Ghi rõ công thức hoặc cập nhật số |
