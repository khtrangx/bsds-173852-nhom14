# Dữ liệu thô (không có trong repo)

Tệp gốc `hn12_eye.sav` (KNHANES V-3, 2012, phân hệ khám mắt; 7.444 người × 190 biến) **không được phân phối lại** theo điều khoản sử dụng của KDCA.

## Cách lấy dữ liệu

Cách nhanh: chạy `python scripts/tai_du_lieu.py` từ thư mục gốc repo. Script mở trang tải của KDCA, chờ bạn đăng nhập và tải tệp, rồi tự tìm tệp trong Downloads, giải nén, chép vào đây và kiểm tra (7.444 dòng, đủ biến, mã SHA-256 lưu ở `data/hn12_eye.sav.sha256`). Thêm `--chay` để chạy luôn toàn bộ pipeline. Các bước làm tay:


1. Truy cập cổng KNHANES của KDCA (`https://knhanes.kdca.go.kr`, mục dữ liệu thô / 원시자료).
2. Đăng ký tài khoản, đồng ý điều khoản sử dụng dữ liệu (chỉ dùng cho nghiên cứu/thống kê, không tái định danh, không phân phối lại, trích dẫn nguồn).
3. Tải dữ liệu năm 2012, chọn tệp khám mắt `hn12_eye` định dạng SPSS (`.sav`).
4. Đặt tệp vào thư mục này: `data/raw/hn12_eye.sav`. Tệp đã bị chặn trong `.gitignore`.
5. Chạy `notebooks/01_cleaning.ipynb`: phụ lục cuối notebook sẽ tái tạo tệp phân tích từ `.sav` và so sánh số dòng.

`[NHÓM ĐIỀN: ngày tải, phiên bản tệp (mod_d = 2019.03.06 theo báo cáo), dung lượng, mã kiểm tra SHA-256 của tệp .sav]`

Giao diện và đường dẫn trên cổng KDCA có thể thay đổi; nhóm kiểm tra lại và ghi đường dẫn chính xác đã dùng.

Trích dẫn: Korea Disease Control and Prevention Agency. *Korea National Health and Nutrition Examination Survey (KNHANES V-3), 2012.*
Mô tả khảo sát: Kweon S. và cs. (2014). Int J Epidemiol, 43(1), 69–77. https://doi.org/10.1093/ije/dyt228
