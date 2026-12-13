## Mô tả thay đổi
<!-- Làm gì, vì sao. Liên kết Issue: Closes #<số> -->

## Loại thay đổi
- [ ] Phân tích / mã nguồn
- [ ] Dữ liệu / từ điển dữ liệu
- [ ] Tài liệu (docs, README)
- [ ] Báo cáo / slide

## Checklist cho người tạo PR
- [ ] Đã chạy `python run_all.py` thành công trên máy mình
- [ ] Kết quả thay đổi (nếu có) đã cập nhật vào `claims/claims.csv` và `claims/CLAIM_REGISTER.md`
- [ ] Tên cột mới (nếu có) đã thêm vào `data/dictionary/DATA_DICTIONARY.md`
- [ ] Có dùng AI: đã ghi vào `prompts/` và `docs/AI_USAGE_DECLARATION.md`
- [ ] Không có dữ liệu cá nhân, API key, tệp `.sav` gốc

## Checklist cho người review (ít nhất 1 thành viên khác)
- [ ] Đọc hiểu mã/diễn giải; kiểm định và giả định phù hợp với `docs/05_STATISTICAL_ANALYSIS_PLAN.md`
- [ ] CI (GitHub Actions) xanh
- [ ] Số liệu trong văn bản khớp bảng trong `reports/tables/`
