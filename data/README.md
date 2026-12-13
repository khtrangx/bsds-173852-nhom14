# data/

| Thư mục / tệp | Nội dung |
|---|---|
| `raw/` | Hướng dẫn tải tệp gốc `hn12_eye.sav` (không phân phối lại) |
| `processed/du_lieu_kho_mat_phan_tich_2012.csv` | Tệp phân tích đã làm sạch: 5.990 người ≥ 19 tuổi × 27 biến (UTF-8 BOM) |
| `processed/du_lieu_mo_hinh_2012.csv` | Tệp trên + 3 cờ complete-case (do `notebooks/01_cleaning.ipynb` sinh ra) |
| `dictionary/DATA_DICTIONARY.md` | Từ điển dữ liệu theo mẫu học phần |
| `dictionary/codebook_bien_2012.csv`, `codebook_gia_tri_2012.csv`, `codebook_2012.xlsx` | Codebook chi tiết của nhóm |

Quy tắc làm sạch (tóm tắt): giữ tuổi ≥ 19; mã 8/9/88/99 của câu hỏi → trống; tái mã hóa 1/2 → 1/0; lọc danh sách trắng miền giá trị;
bỏ cột rỗng/hằng số (`E_Q_EXC`, `year`, `E_ex`); tạo `khomat_cd_hoac_tc`, `khomat_4nhom`, `nhom_tuoi`. Chi tiết: báo cáo tổng hợp mục III và `docs/02`.

**Lưu ý quyền riêng tư:** tệp processed là dữ liệu vi mô dẫn xuất từ KNHANES (còn mã `ID`). Khuyến nghị để repo ở chế độ riêng tư (mời giảng viên),
hoặc xóa cột `ID`, `ID_fam` trước khi công khai. Xem `docs/07`.
