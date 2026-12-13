# Hướng dẫn đưa repo lên GitHub và vận hành theo sổ tay

Thời gian ước tính: 30–45 phút. Cần: tài khoản GitHub của cả hai thành viên, Git, (khuyến nghị) GitHub CLI `gh`.

## Bước 1. Tạo repo và đẩy bản đầu tiên

1. Trên GitHub: **New repository** → tên `kho-mat-knhanes-2012` → chọn **Private** (khuyến nghị vì dữ liệu vi mô KNHANES, xem docs/07) → **không** tick tạo README.
2. Trên máy (trong thư mục đã giải nén):

```bash
cd kho-mat-knhanes-2012
git init -b main
git add .
git commit -m "chore: khởi tạo repo theo cấu trúc 7 thư mục"
git remote add origin https://github.com/<owner>/kho-mat-knhanes-2012.git
git push -u origin main
```

> Đây là lần duy nhất push thẳng lên `main`. Ngay sau đó bật bảo vệ nhánh ở bước 2.

3. **Settings → Collaborators**: mời thành viên còn lại và giảng viên.

## Bước 2. Bảo vệ nhánh main (bắt buộc PR + review)

**Settings → Branches → Add branch protection rule** (hoặc Rulesets) cho `main`:
- Require a pull request before merging → Require approvals: **1**
- Require status checks to pass → chọn `reproduce` (workflow "Tái lập phân tích", xuất hiện sau lần chạy đầu)
- Do not allow bypassing the above settings

## Bước 3. Issues, Milestones, Project board

Cách nhanh (GitHub CLI):

```bash
gh auth login
bash scripts/github_setup.sh <owner>/kho-mat-knhanes-2012 <user_Khanh> <user_Trang>
```

Script tạo 6 nhãn, 5 milestone (M1–M5 theo các mốc nộp biểu mẫu) và 12 Issue đã gán người. Sửa người phụ trách trong script cho đúng phân công thật.
Sau đó: tab **Projects → New project → Board**, đặt 4 cột **To Do / In Progress / Review / Done**, thêm các Issue vào board.

## Bước 4. Làm việc hằng ngày qua Pull Request

```bash
git checkout -b docs/1-cau-hoi-lam-sang       # nhánh theo số Issue
# ... sửa tệp ...
python run_all.py                              # nếu sửa mã/dữ liệu
git add . && git commit -m "docs(01): điền ngày khóa câu hỏi. Closes #1"
git push -u origin docs/1-cau-hoi-lam-sang
gh pr create --fill                            # hoặc tạo PR trên web
```

Người còn lại vào PR → **Files changed → Review changes → Approve** (hoặc Request changes) theo checklist trong mẫu PR. CI phải xanh rồi mới **Merge**.
Kéo thẻ Issue qua các cột Kanban tương ứng.

Gợi ý tạo PR đầu tiên thật sự có nội dung: Issue "Sửa báo cáo tổng hợp theo docs/02 mục 4.5" hoặc "Điền các ô [NHÓM ĐIỀN]" (tìm bằng `grep -rn "NHÓM" docs prompts`).

## Bước 5. Release

- Giữa kỳ: tag `v0.5.0` (sau M3). Cuối kỳ: `v1.0.0`.
- Làm theo `releases/README.md` (đóng gói zip mã nguồn đóng băng + tạo GitHub Release).

## Danh mục kiểm tra trước khi nộp (sổ tay mục 6)

| # | Hạng mục | Trạng thái trong gói này |
|---|---|---|
| 1 | Repo có đủ 7 thư mục, cấp quyền cho giảng viên | 7 thư mục có sẵn; **nhóm tạo repo và mời giảng viên** |
| 2 | README đủ 5 mục, chạy thử trên máy sạch | Có; CI chạy trên máy sạch ở mỗi PR |
| 3 | 8 biểu mẫu điền đầy đủ | Có nội dung; **còn các ô `[NHÓM ĐIỀN]`** |
| 4 | Từ điển dữ liệu khớp 100% tên cột | Có, kiểm tra tự động trong notebook 01 |
| 5 | Mọi trích dẫn được kiểm chứng | 11 tài liệu đã xác minh metadata/DOI; **nhóm đọc toàn văn và tick** |
| 6 | Kiểm định có kiểm tra giả định, KTC/cỡ ảnh hưởng | Có (notebook 03 mục 4, mọi OR có KTC 95%) |
| 7 | AI declaration + prompt log | Có cho lần dùng Claude này; **nhóm bổ sung các lần khác** |
| 8 | Claims liên kết bằng chứng | 22 claims |
| 9 | Ẩn danh, không lộ API key | Không có key; **nhóm quyết định về cột ID nếu repo công khai** |
| 10 | Release v1.0.0 | **Nhóm tạo trên GitHub** theo releases/README.md |
