# 07. Đánh giá đạo đức nghiên cứu (Ethical Review)

## 1. Quyền riêng tư & Bảo mật (Privacy)

| Mục | Đánh giá |
|---|---|
| Phê duyệt đạo đức gốc | KNHANES do KDCA thực hiện; người tham gia ký đồng ý tham gia. `[NHÓM ĐIỀN: số phê duyệt IRB của KNHANES 2012 theo hướng dẫn sử dụng dữ liệu của KDCA, nếu giảng viên yêu cầu]` |
| Phê duyệt cho dự án này | Phân tích thứ cấp dữ liệu công cộng đã ẩn danh, mục đích học tập; `[NHÓM: xác nhận với giảng viên có cần đơn miễn xét duyệt không]` |
| Thông tin định danh (PII/PHI) | Không có tên, số định danh công dân, địa chỉ, ngày sinh, số điện thoại. Theo danh sách 18 định danh của HIPAA Safe Harbor: tuổi > 89 phải gộp (KNHANES gộp từ 80, chặt hơn); đơn vị địa lý nhỏ hơn bang phải loại (dữ liệu chỉ có 16 tỉnh/thành và mã cụm PSU) |
| Định danh còn lại | `ID`, `ID_fam` (mã giả danh của KDCA), `psu`. Dùng để ghép dữ liệu KNHANES khác; không thể tự nó định danh người. Nguy cơ tái định danh thấp nhưng không bằng 0 khi kết hợp tuổi + giới + tỉnh + nghề |
| Biện pháp trong repo | Không phân phối lại tệp `.sav` gốc (`.gitignore`); không ghép thêm nguồn ngoài; không công bố bảng có ô < 5 người theo tỉnh; không có API key trong mã |
| GDPR / luật Hàn Quốc | Dữ liệu thuộc Hàn Quốc (Personal Information Protection Act); repo tuân thủ điều khoản sử dụng của KDCA: chỉ dùng cho nghiên cứu, không tái định danh, trích dẫn nguồn |
| **Rủi ro cần nhóm quyết định** | Tệp `du_lieu_kho_mat_phan_tich_2012.csv` là dữ liệu vi mô dẫn xuất từ KNHANES (còn ID). Nếu repo **công khai**, nên (a) để repo riêng tư và mời giảng viên, hoặc (b) xóa cột `ID`, `ID_fam` trước khi push, hoặc (c) không commit tệp dữ liệu, chỉ hướng dẫn tải. Mặc định trong gói này: dữ liệu có trong repo, **khuyến nghị repo riêng tư** |

## 2. Công bằng & Thiên kiến (Fairness & Bias)

Nguồn: `notebooks/05_subgroup_fairness.ipynb`, `reports/tables/05_hieu_nang_theo_nhom.csv`, Hình 6. MH3, ngưỡng chung 0,211.

| Phân nhóm | AUROC (KTC 95%) | O/E | Độ nhạy | Độ đặc hiệu |
|---|---|---|---|---|
| Tổng thể | 0,66 (0,64–0,68) | 1,00 | 0,70 | 0,53 |
| Nam | 0,62 (0,58–0,65) | 1,00 | **0,10** | 0,96 |
| Nữ | 0,59 (0,57–0,61) | 1,00 | **0,98** | 0,04 |
| 19–29 tuổi | 0,71 (0,66–0,76) | 1,00 | 0,74 | 0,58 |
| 60–69 tuổi | 0,61 (0,56–0,65) | 1,00 | 0,75 | 0,41 |
| Thành thị | 0,66 (0,64–0,68) | 1,03 | 0,71 | 0,53 |
| Nông thôn | 0,66 (0,60–0,72) | **0,85** (0,70–1,04) | 0,70 | 0,55 |
| Thu nhập thấp / cao | 0,65 / 0,63 | 1,00 / 1,00 | 0,78 / 0,65 | 0,44 / 0,54 |

**Phát hiện**

1. **Bất công nghiêm trọng theo giới khi áp ngưỡng chung**: vì giới là yếu tố dự báo mạnh nhất, hầu như mọi phụ nữ bị gắn cờ (độ nhạy 0,98, độ đặc hiệu 0,04)
   còn **90% nam giới khô mắt bị bỏ sót**. Mô hình đúng "về trung bình" nhưng không công bằng về sai số. Nếu dùng, cần ngưỡng riêng theo giới hoặc thêm biến
   phân biệt được bên trong mỗi giới.
2. AUROC kém hơn ở nhóm 60–69 tuổi và ở từng giới riêng → mô hình chủ yếu "biết" giới và tuổi, ít thông tin phân biệt khác.
3. **Nông thôn**: mô hình dự đoán cao hơn thực tế (O/E 0,85), phù hợp với việc tỷ lệ được chẩn đoán ở nông thôn thấp hơn (6,9% so với 12,5%) và thiếu biến khu vực trong mô hình.
4. Với nhóm định nghĩa bởi biến có trong mô hình, O/E = 1 là do cấu trúc toán học, không phải bằng chứng công bằng.
5. **Thiên kiến dữ liệu**: (a) "được chẩn đoán" phụ thuộc tiếp cận y tế → mô hình MH1 học cả bất bình đẳng tiếp cận (học vấn cao → được chẩn đoán nhiều hơn;
   MH4: aOR 2,06–2,10 cho học vấn ≥ THPT trong số người có triệu chứng); (b) dữ liệu chỉ có người Hàn Quốc, không có thông tin sắc tộc; sắc tố da không liên quan bài toán;
   (c) người ≥ 80 tuổi bị gộp, người không tham gia khám bị loại.

## 3. An toàn triển khai (Safety & Deployment Risks)

- **Vai trò**: kết quả là bằng chứng dịch tễ học ở cấp quần thể. Mô hình **không phải** công cụ hỗ trợ quyết định lâm sàng (CDSS) đã được kiểm định và
  **không được dùng để chẩn đoán hoặc loại trừ khô mắt** ở cá nhân.
- Nếu trong tương lai phát triển thành công cụ sàng lọc: bắt buộc có bác sĩ giám sát (human-in-the-loop), chẩn đoán xác định bằng khám lâm sàng
  (TBUT, Schirmer, nhuộm fluorescein, OSDI), kiểm định ngoài, ngưỡng riêng theo giới, theo dõi hiệu năng sau triển khai.
- **Rủi ro diễn giải sai**: aOR là liên quan, không phải nhân quả (không được nói "phẫu thuật mắt gây khô mắt gấp 1,9 lần" mà không nêu thiết kế cắt ngang).
- **Rủi ro kỳ thị**: tránh diễn giải "phụ nữ/người học vấn thấp là nhóm có vấn đề"; nhấn mạnh khác biệt tiếp cận dịch vụ là vấn đề hệ thống.
