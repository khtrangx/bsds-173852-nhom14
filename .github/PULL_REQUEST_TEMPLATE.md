## Mô tả thay đổi
<!-- Làm gì, vì sao. Liên kết Issue: Closes #<số> -->

## Loại thay đổi
- [x] Phân tích / mã nguồn
- [x] Dữ liệu / từ điển dữ liệu
- [x] Tài liệu (docs, README)
- [x] Báo cáo / slide

## Checklist cho người tạo PR
- [x] Đã chạy `python run_all.py` thành công trên máy mình
- [x] Kết quả thay đổi (nếu có) đã cập nhật vào `claims/claims.csv` và `claims/CLAIM_REGISTER.md`
- [x] Tên cột mới (nếu có) đã thêm vào `data/dictionary/DATA_DICTIONARY.md`
- [x] Có dùng AI: đã ghi vào `prompts/` và `docs/AI_USAGE_DECLARATION.md`
- [x] Không có dữ liệu cá nhân, API key, tệp `.sav` gốc

## Checklist cho người review (ít nhất 1 thành viên khác)
- [x] Đọc hiểu mã/diễn giải; kiểm định và giả định phù hợp với `docs/05_STATISTICAL_ANALYSIS_PLAN.md`
- [x] CI (GitHub Actions) xanh
- [x] Số liệu trong văn bản khớp bảng trong `reports/tables/`
