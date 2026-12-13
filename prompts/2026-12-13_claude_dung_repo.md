# Nhật ký sử dụng AI: đưa bài của nhóm lên GitHub theo sổ tay học phần (Claude)

Bản tóm tắt; không lưu nguyên văn hội thoại.

| Mục | Nội dung |
|---|---|
| Ngày | 2026-12-13 |
| Công cụ / mô hình | Claude (Anthropic), mô hình Claude Opus 5.5, có công cụ chạy mã Python và tìm kiếm web |
| Người dùng | Đào Khánh Trang |
| Mục đích | Đối chiếu bài của nhóm với sổ tay học phần, liệt kê phần còn thiếu, sắp xếp bài của nhóm thành repo đúng chuẩn và chạy lại để kiểm tra |
| Tài liệu của nhóm đưa cho AI | Dữ liệu sạch và dữ liệu phân tích, từ điển biến, codebook, 8 script xử lý và phân tích (`scripts/`), 5 notebook, bảng biểu và đồ thị gốc, báo cáo tổng hợp (.docx), slide tuần 8 (.pptx) |

## Sản phẩm của nhóm (AI không viết)

- Dữ liệu đã làm sạch và chốt (`data/processed/`), từ điển biến, codebook (`data/dictionary/`).
- 8 script trong `scripts/`: đọc, làm sạch, chốt dữ liệu, kiểm tra dữ liệu thô, tạo codebook, phân tích có trọng số, bảng biểu và đồ thị, sửa font.
- 5 notebook trong `notebooks/` (01 làm sạch/kiểm tra → 05 công bằng).
- Bảng kết quả và đồ thị gốc (`reports/tables/ban_goc_nhom/`), báo cáo tổng hợp, slide tuần 8.

## Việc AI đã làm

1. Đối chiếu bài của nhóm với sổ tay, liệt kê phần còn thiếu.
2. Sắp xếp bài của nhóm vào cấu trúc thư mục của học phần; sửa đường dẫn trong script của nhóm để chạy được trong repo; chạy lại script và notebook để kiểm tra.
3. Viết `src/khomat/` (ước lượng mẫu phức hợp, đánh giá mô hình), `run_all.py`, `requirements.txt`, `scripts/tai_du_lieu.py` (lấy và kiểm tra tệp gốc KDCA).
4. Tìm tài liệu trên web, chỉ giữ 11 tài liệu có metadata và DOI xác minh được từ nguồn chính thức.
5. Soạn bản nháp docs 01–08, README, claims, case study, hướng dẫn GitHub, mẫu Issue/PR, workflow CI dựa trên nội dung bài của nhóm.

**Nhóm đã dùng gì / bỏ gì:** `[NHÓM ĐIỀN sau khi rà soát]`

## Kiểm chứng

- Chạy lại notebook 02/03 của nhóm: khớp bảng nhóm đã nộp (27/27 tỷ lệ, 32/32 OR; 11,4% (10,2–12,7), aOR nữ 3,09 (2,39–3,98)).
- Chạy lại 4 script của nhóm trong repo: kết quả trùng giá trị với tệp đã có.
- Phát hiện sai lệch trong báo cáo cũ (n = 5.160 không tái lập được; 15 → 14 ca; vài số trong lời văn mục 7.2 lệch bảng); xem `docs/02`, mục 4.5.
- `[NHÓM ĐIỀN: thành viên nào đã chạy lại, đọc lại phần nào]`

## Hạn chế đã biết

Văn bản docs là bản nháp, nhóm cần đọc và viết lại bằng lời của mình; các ô `[NHÓM ĐIỀN]` AI không thể biết.
