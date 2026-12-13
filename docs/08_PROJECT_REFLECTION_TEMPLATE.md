# 08. Tổng kết & Bài học kinh nghiệm (Project Reflection)

> Phần dưới gồm (A) bài học rút ra từ quá trình kiểm toán và tái lập mà nhóm có thể dùng ngay, và (B) phần **nhóm bắt buộc tự viết** bằng trải nghiệm thật của mình.
> Giảng viên chấm phần này dựa trên sự phản tư cá nhân; đừng để nguyên mẫu.

## A. Bài học kỹ thuật (đã ghi nhận trong dự án)

| Thách thức | Cách xử lý | Bài học |
|---|---|---|
| Nhãn tiếng Hàn trong `.sav` bị lỗi font (CP949) và lệch cột CSV ở 6 biến trọng số | Đọc `latin1` → giải mã `cp949` → lưu `utf-8-sig`; dùng `csv.reader` | Kiểm tra mã hóa ký tự ngay khi nhập dữ liệu |
| Mã 8/9 vừa là mã thiếu (câu hỏi) vừa là mã thật (`region` = Gyeonggi/Gangwon) | Danh sách trắng theo từng biến thay vì thay thế mã toàn cục | Không bao giờ thay mã thiếu "đại trà" |
| Dữ liệu khảo sát có trọng số, tầng, cụm | Phương sai tuyến tính hóa Taylor, df = 167, phân tích miền con | Bỏ qua thiết kế làm KTC hẹp giả tạo (DEFF hệ số 1,1–2,3) |
| Biến "lần khám mắt gần nhất" có vẻ là yếu tố nguy cơ | Loại khỏi mô hình (đảo ngược nhân quả, Hình 3: 65% người có cả chẩn đoán và triệu chứng đã khám trong 1 năm so với 25% người không bệnh) | Nghĩ về chiều nhân quả trước khi chọn biến |
| Báo cáo ghi n = 5.160 nhưng mô hình thật có n = 5.341/5.329; vài con số trong lời văn lệch bảng | Pipeline tự đối chiếu với bảng gốc bằng `assert`; claim register | Viết số liệu từ bảng do code sinh ra, không gõ tay |
| Mô hình "tốt về trung bình" nhưng bất công theo giới khi áp ngưỡng | Đánh giá theo phân nhóm | Luôn đánh giá hiệu năng theo nhóm nhạy cảm |

## B. Phần nhóm tự viết.

### B1. Bài học kinh nghiệm cá nhân

- **Lê Quốc Khánh**: Trong khoa học dữ liệu y sinh, độ tin cậy của kết luận thống kê được quyết định ngay ở bước kiểm toán ngữ nghĩa dữ liệu và tôn trọng thiết kế mẫu ban đầu, chứ không nằm ở độ phức tạp của thuật toán chạy ở bước cuối.
- **Đào Khánh Trang**: Trong dịch tễ học y sinh, "tỷ lệ được chẩn đoán" phản ánh hành vi tiếp cận dịch vụ y tế chứ không đồng nhất với gánh nặng bệnh thực tế — vì vậy việc thiết kế nhiều tầng biến kết cục và kiểm soát thiên lệch nhân quả quan trọng hơn việc chạy một mô hình đơn lẻ.

### B2. Làm việc nhóm và quy trình GitHub

`[Phân công thực tế, cách dùng Issues/PR/review, điều sẽ làm khác đi]`

### B3. Sử dụng AI

`[AI giúp gì, sai ở đâu, nhóm kiểm chứng thế nào; liên kết tới docs/AI_USAGE_DECLARATION.md]`

## C. Hướng phát triển tiếp theo

1. **Dữ liệu**: gộp KNHANES 2010–2012 (cùng câu hỏi khô mắt) để tăng cỡ mẫu và kiểm định ngoài theo năm; ghép các biến từ `HN12_ALL` (bệnh tuyến giáp, trầm cảm/stress,
   hút thuốc, kính áp tròng nếu có) để giảm nhiễu sót.
2. **Phương pháp**: điền khuyết nhiều lần (MICE) cho biến độc lập; hồi quy logistic đa thức cho 4 kiểu hình (`khomat_4nhom`); mô hình có tương tác giới × tuổi.
3. **Mô hình dự đoán**: thử thêm biến, ngưỡng riêng theo giới, kiểm định ngoài; so sánh với mô hình học máy (gradient boosting) nhưng ưu tiên hiệu chuẩn.
4. **Chuyển giao**: bảng câu hỏi triệu chứng chuẩn hóa (ví dụ OSDI) cho nhóm nguy cơ cao tại phòng khám đa khoa; thiết kế nghiên cứu tương tự ở Việt Nam.
