# data/

| Thư mục / tệp | Nội dung | Có trên GitHub? |
|---|---|---|
| `raw/hn12_eye.sav` | Tệp gốc KNHANES 2012 của KDCA (7.444 người × 190 biến) | Không |
| `raw/du_lieu_kho_mat_sach_2012.csv`, `raw/du_lieu_kho_mat_phan_tich_2012.csv`, `raw/du_lieu_mo_hinh_2012.csv` | Tệp cấp cá nhân do script của nhóm dẫn xuất từ `.sav` (5.990 người ≥ 19 tuổi × 27 biến) | Không |
| `processed/du_lieu_mo_phong_2012.csv` | Dữ liệu **mô phỏng** cùng 27 cột, sinh bởi `scripts/01_tao_du_lieu_mo_phong.py`, không chứa người thật | Có (CC0) |
| `scripts/01_tao_du_lieu_mo_phong.py` | Sinh dữ liệu mô phỏng từ tham số tổng hợp (seed 42) | Có |
| `data_dictionary.csv`, `manifest.yml` | Từ điển cột và nguồn/giấy phép theo mẫu học phần | Có |
| `dictionary/` | Codebook chi tiết của nhóm (`DATA_DICTIONARY.md`, `codebook_*.csv`, `codebook_2012.xlsx`) | Có |

**Hai chế độ chạy.** `src/khomat/variables.py` tự chọn dữ liệu:
- Có `data/raw/du_lieu_kho_mat_phan_tich_2012.csv` (máy nhóm): notebook chạy trên dữ liệu thật, ghi kết quả vào `reports/tables/`, `reports/figures/`.
- Không có (máy người chấm, `python run.py check`): notebook chạy trên dữ liệu mô phỏng, ghi vào `reports/mo_phong/` (không commit).
  Kết quả mô phỏng chỉ để chứng minh mã chạy được, **không** dùng để kết luận.

Quy tắc làm sạch (tóm tắt): giữ tuổi ≥ 19; mã 8/9/88/99 của câu hỏi → trống; tái mã hóa 1/2 → 1/0; lọc danh sách trắng miền giá trị;
bỏ cột rỗng/hằng số (`E_Q_EXC`, `year`, `E_ex`); tạo `khomat_cd_hoac_tc`, `khomat_4nhom`, `nhom_tuoi`. Chi tiết: `docs/02`.

Pipeline tạo tệp thật (chạy trên máy nhóm, sau khi đặt `hn12_eye.sav` vào `data/raw/`):
`scripts/doc_du_lieu.py` → `scripts/lam_sach_du_lieu.py` → `scripts/chot_du_lieu_moi.py` (đầu ra đều ở `data/raw/`).

## Dữ liệu thô (data/raw/, không có trong repo)


Tệp gốc `hn12_eye.sav` (KNHANES V-3, 2012, phân hệ khám mắt; 7.444 người × 190 biến) **không được phân phối lại** theo điều khoản sử dụng của KDCA.

### Cách lấy dữ liệu

Cách nhanh: chạy `python scripts/tai_du_lieu.py` từ thư mục gốc repo. Script mở trang tải của KDCA, chờ bạn đăng nhập và tải tệp, rồi tự tìm tệp trong Downloads, giải nén, chép vào đây và kiểm tra (7.444 dòng, đủ biến, mã SHA-256 lưu ở `data/hn12_eye.sav.sha256`). Thêm `--chay` để chạy luôn toàn bộ pipeline. Các bước làm tay:


1. Truy cập cổng KNHANES của KDCA (`https://knhanes.kdca.go.kr`, mục dữ liệu thô / 원시자료).
2. Đăng ký tài khoản, đồng ý điều khoản sử dụng dữ liệu (chỉ dùng cho nghiên cứu/thống kê, không tái định danh, không phân phối lại, trích dẫn nguồn).
3. Tải dữ liệu năm 2012, chọn tệp khám mắt `hn12_eye` định dạng SPSS (`.sav`).
4. Đặt tệp vào thư mục này: `data/raw/hn12_eye.sav`. Cả thư mục `data/raw/` đã bị chặn trong `.gitignore`.
5. Chạy `notebooks/01_cleaning.ipynb`: phụ lục cuối notebook sẽ tái tạo tệp phân tích từ `.sav` và so sánh số dòng.

`[NHÓM ĐIỀN: ngày tải, phiên bản tệp (mod_d = 2019.03.06 theo báo cáo), dung lượng, mã kiểm tra SHA-256 của tệp .sav]`

Giao diện và đường dẫn trên cổng KDCA có thể thay đổi; nhóm kiểm tra lại và ghi đường dẫn chính xác đã dùng.

Trích dẫn: Korea Disease Control and Prevention Agency. *Korea National Health and Nutrition Examination Survey (KNHANES V-3), 2012.*
Mô tả khảo sát: Kweon S. và cs. (2014). Int J Epidemiol, 43(1), 69–77. https://doi.org/10.1093/ije/dyt228
