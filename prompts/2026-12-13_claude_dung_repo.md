# Nhật ký sử dụng AI: dựng repo GitHub theo sổ tay học phần (Claude)

Bản tóm tắt; không lưu nguyên văn hội thoại.

| Mục | Nội dung |
|---|---|
| Ngày | 2026-12-13 |
| Công cụ / mô hình | Claude (Anthropic), mô hình Claude Opus 5.5, có công cụ chạy mã Python và tìm kiếm web |
| Người dùng | Đào Khánh Trang |
| Mục đích | (1) Đối chiếu tài liệu nhóm đã có với sổ tay học phần, liệt kê phần còn thiếu; (2) dựng khung repo và mã tái lập để nhóm tập trung vào kiểm chứng và diễn giải |
| Đầu vào AI được xem | Dữ liệu phân tích và codebook của nhóm, các bảng kết quả (`bang*.csv`, `ket_qua_*.csv`, `ghi_chu.csv`), báo cáo tổng hợp (.docx), slide tuần 8 (.pptx), sổ tay hướng dẫn dự án |
| Sản phẩm bị ảnh hưởng | Toàn bộ repo này trừ dữ liệu, codebook và báo cáo/slide gốc của nhóm |

## Việc AI đã làm

1. Đọc dữ liệu, codebook, báo cáo và slide; liệt kê phần đã có và phần còn thiếu so với sổ tay.
2. Viết `src/khomat/survey.py`: ước lượng tỷ lệ và hồi quy logistic theo thiết kế mẫu phức hợp (tuyến tính hóa Taylor, df = 167).
3. Viết và chạy 5 notebook (01 làm sạch/kiểm tra → 05 công bằng), `run_all.py`, `requirements.txt` có ghim phiên bản.
4. Tìm tài liệu trên web, chỉ giữ 11 tài liệu có metadata và DOI xác minh được từ nguồn chính thức.
5. Soạn bản nháp docs 01–08, README, từ điển dữ liệu, claims, case study, hướng dẫn GitHub, mẫu Issue/PR, workflow CI.

**Nhóm đã dùng gì / bỏ gì:** `[NHÓM ĐIỀN sau khi rà soát]`

## Kiểm chứng

- Tự động: notebook 02/03 so sánh với bảng nhóm đã nộp (27/27 tỷ lệ, 32/32 OR khớp; tái lập 11,4% (10,2–12,7) và aOR nữ 3,09 (2,39–3,98)).
- Phát hiện sai lệch trong báo cáo cũ của nhóm (n = 5.160 không tái lập được; 15 → 14 ca; vài số trong lời văn mục 7.2 lệch bảng); xem `docs/02`, mục 4.5.
- `[NHÓM ĐIỀN: thành viên nào đã chạy lại, đọc lại phần nào]`

## Hạn chế đã biết

Phân tích MH4, độ nhạy S1–S4, đánh giá mô hình và công bằng là đề xuất của AI (nhóm cần hiểu và tự trình bày được); văn bản docs là bản nháp; các ô `[NHÓM ĐIỀN]` AI không thể biết.
