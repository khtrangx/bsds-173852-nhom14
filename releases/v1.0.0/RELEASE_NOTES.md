# v1.0.0: Bản phát hành cuối kỳ

**Đề tài:** Hồi quy logistic đánh giá yếu tố nguy cơ và khoảng trống chẩn đoán Hội chứng khô mắt (KNHANES 2012)
**Nhóm:** Lê Quốc Khánh, Đào Khánh Trang · **Ngày:** `[NHÓM ĐIỀN]`

## Nội dung
- 5 notebook chạy tuần tự bằng `python run_all.py` (Python 3.13, seed 42), tái lập 100% tỷ lệ và OR đã báo cáo.
- 8 biểu mẫu docs 01–08, tuyên bố sử dụng AI, nhật ký prompt, sổ đăng ký 22 tuyên bố khoa học.
- Báo cáo tổng hợp, slide, case study, 6 hình và bảng kết quả.

## Kết quả chính
- Tỷ lệ có trọng số: được chẩn đoán 11,4% (10,2–12,7); có triệu chứng 19,5% (17,8–21,4); gộp 21,1% (19,5–22,9).
- 49,7% (44,7–54,6) người có triệu chứng chưa từng được chẩn đoán.
- MH3: nữ aOR 2,64 (2,13–3,26); từng phẫu thuật mắt 1,88 (1,52–2,31); tiền sử gia đình 1,37 (1,10–1,72); 60–69 tuổi 1,75 (1,26–2,42).
- Học vấn chỉ liên quan đến được chẩn đoán (MH1), không đến có triệu chứng (MH2).
- MH3 AUROC 0,662 (0,641–0,684), hiệu chuẩn tốt; không phù hợp để sàng lọc cá nhân; bất công theo giới khi dùng ngưỡng chung.

## Tái lập
```bash
pip install -r requirements.txt && python run_all.py
```
