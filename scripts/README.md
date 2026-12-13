# Script pipeline gốc của nhóm

Chạy từ bất kỳ thư mục nào; đường dẫn tính theo thư mục gốc repo.

| Bước | Script | Đọc | Ghi |
|---|---|---|---|
| tải | `tai_du_lieu.py` | tệp tải từ KDCA (Downloads hoặc đường dẫn) | `data/raw/hn12_eye.sav`, `data/hn12_eye.sav.sha256`; `--chay` chạy cả pipeline |
| 0 | `doc_du_lieu.py` | `data/raw/hn12_eye.sav` | `data/dictionary/tu_dien_bien_hn12_eye.csv` |
| 0b | `sua_font_csv.py` | `data/dictionary/tu_dien_bien_hn12_eye.csv` | (ghi đè, sửa mã hóa) |
| 0c | `kiem_tra_du_lieu_tho.py` | `data/raw/hn12_eye.sav` (hoặc đường dẫn truyền vào) | `reports/tables/bao_cao_kiem_tra_bien.csv`, `bao_cao_kiem_tra_tong_quan.txt` |
| 1 | `lam_sach_du_lieu.py` | `data/raw/hn12_eye.sav` | `data/processed/du_lieu_kho_mat_sach_2012.csv` |
| 2 | `chot_du_lieu_moi.py` | `data/processed/du_lieu_kho_mat_sach_2012.csv` | `data/processed/du_lieu_kho_mat_phan_tich_2012.csv` |
| 3 | `tao_codebook.py` | `data/processed/du_lieu_kho_mat_phan_tich_2012.csv` | `data/dictionary/codebook_*` |
| 4 | `phan_tich_co_trong_so.py` | `data/processed/du_lieu_kho_mat_phan_tich_2012.csv` | `reports/tables/ban_goc_nhom/ket_qua_*.csv` |
| 5 | `bang_bieu_do_thi.py` | dữ liệu phân tích + `ket_qua_hoi_quy_2012.csv` | `reports/tables/ban_goc_nhom/` (bảng, Excel, hình PNG) |

File `.sav` gốc của KDCA không đưa lên repo (xem `data/raw/README.md`): tự tải về và đặt vào `data/raw/`. Từ bước 2 trở đi chạy được ngay với dữ liệu có sẵn trong repo.
