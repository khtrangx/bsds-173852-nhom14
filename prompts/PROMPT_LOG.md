# Nhật ký prompt

Ghi prompt quan trọng và lý do dùng. Prompt ghi dạng tóm tắt.

| Ngày | Công cụ | Prompt | Mục đích | Đầu ra đã dùng | Cách kiểm chứng |
|---|---|---|---|---|---|
| 13/12/2026 | Claude Opus 5.5 | Đối chiếu bài của nhóm với sổ tay học phần, liệt kê phần còn thiếu | Biết repo còn thiếu gì trước khi nộp | Danh sách phần thiếu | Nhóm đối chiếu lại với sổ tay |
| 13/12/2026 | Claude Opus 5.5 | Sắp xếp bài của nhóm lên GitHub theo cấu trúc học phần, sửa đường dẫn script cho chạy trong repo | Đưa bài lên repo chạy lại được | Cấu trúc thư mục, đường dẫn trong `scripts/`, `src/khomat/`, `run_all.py`, `requirements.txt`, CI | Chạy lại notebook 02/03 và 4 script của nhóm: khớp 27/27 tỷ lệ, 32/32 OR |
| 13/12/2026 | Claude Opus 5.5 | Tìm tài liệu tham khảo về khô mắt và KNHANES | Tổng quan y văn | 11 tài liệu có DOI trong `docs/03` | `[NHÓM ĐIỀN: đã mở DOI, đọc toàn văn]` |
| 13/12/2026 | Claude Opus 5.5 | Soạn nháp biểu mẫu docs 01–08, README, claims từ nội dung bài của nhóm | Điền đủ biểu mẫu bắt buộc | Bản nháp, nhóm sửa lại | `[NHÓM ĐIỀN: ai đã đọc và sửa phần nào]` |
| 13/12/2026 | Claude Opus 5.5 | Viết script lấy và kiểm tra tệp gốc hn12_eye.sav | Tái lập từ dữ liệu gốc KDCA | `scripts/tai_du_lieu.py` | Thử với tệp giả; `[NHÓM ĐIỀN: chạy với tệp thật]` |
| 20/12/2026 | Claude Opus 5.5 | Sửa repo theo yêu cầu nộp cuối kỳ M4 (thông báo của thầy và mẫu `bsds-project-template`) | Qua `python run.py check M4`, gỡ dữ liệu cá nhân và họ tên khỏi repo | Dữ liệu mô phỏng, sửa thiết lập notebook, khung `final_report.md`, progress M3/M4, `CONTRIBUTIONS.md`, căn chỉnh docs 06–08 | Chạy lại 5 notebook trên dữ liệu thật: `reports/tables/` không đổi; chạy `run.py check M4` trên bản sao không có dữ liệu thật |
| `[NHÓM ĐIỀN]` | Claude | `[NHÓM ĐIỀN]` | Làm slide tuần 8 | `[NHÓM ĐIỀN]` | `[NHÓM ĐIỀN]` |
| `[NHÓM ĐIỀN]` | Gemini | `[NHÓM ĐIỀN]` | Viết `doc_du_lieu.py`, sửa lỗi font CP949, viết báo cáo tổng hợp | `[NHÓM ĐIỀN]` | `[NHÓM ĐIỀN]` |
| 11/12/2026 | Gemini (TV1) | `[NHÓM ĐIỀN]` | Làm biểu đồ, bảng biểu (lý do: chưa có kiến thức) | Biểu đồ, bảng biểu | `[NHÓM ĐIỀN]` |
