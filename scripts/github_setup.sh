#!/usr/bin/env bash
# Tạo nhãn, milestone và các Issue mẫu cho repo bằng GitHub CLI (gh).
# Dùng:  gh auth login   (một lần)
#        bash scripts/github_setup.sh <owner>/<repo> <github_user_Khanh> <github_user_Trang>
set -euo pipefail
REPO="$1"; KHANH="${2:-}"; TRANG="${3:-}"

for l in "task:0e8a16" "bug:d73a4a" "data:5319e7" "analysis:1d76db" "docs:fbca04" "ai-log:c5def5"; do
  gh label create "${l%%:*}" --color "${l##*:}" --repo "$REPO" --force
done

ms() { gh api "repos/$REPO/milestones" -f title="$1" -f description="$2" >/dev/null && echo "Milestone: $1"; }
ms "M1 – Câu hỏi & dữ liệu"      "docs/01, docs/02, data dictionary"
ms "M2 – Y văn & tái lập"        "docs/03, docs/04, môi trường, notebook 01"
ms "M3 – Phân tích (giữa kỳ)"    "docs/05 SAP, notebook 02-03; release v0.5.0"
ms "M4 – Đánh giá & đạo đức"     "docs/06, docs/07, notebook 04-05"
ms "M5 – Cuối kỳ"                "docs/08, báo cáo, slide, case study, claims; release v1.0.0"

issue() { # title, body, labels, milestone, assignee
  gh issue create --repo "$REPO" --title "$1" --body "$2" --label "$3" --milestone "$4" ${5:+--assignee "$5"}
}
issue "Hoàn thiện câu hỏi lâm sàng PECO + H0/Ha" "docs/01" "docs" "M1 – Câu hỏi & dữ liệu" "$TRANG"
issue "Kiểm toán dữ liệu: FAIR, missingness, sửa sai lệch n=5.160" "docs/02, notebook 01" "data" "M1 – Câu hỏi & dữ liệu" "$KHANH"
issue "Đọc toàn văn 11 tài liệu, tick cột xác minh" "docs/03" "docs" "M2 – Y văn & tái lập" "$TRANG"
issue "Chạy run_all.py trên máy sạch, ghi phiên bản" "docs/04" "task" "M2 – Y văn & tái lập" "$KHANH"
issue "Rà soát SAP, điền ngày khóa SAP" "docs/05" "analysis" "M3 – Phân tích (giữa kỳ)" "$KHANH"
issue "Diễn giải hồi quy MH1–MH3 và MH4" "notebook 03, claims C-07..C-15" "analysis" "M3 – Phân tích (giữa kỳ)" "$TRANG"
issue "Đánh giá mô hình: AUROC, hiệu chuẩn, FN/FP" "docs/06, notebook 04" "analysis" "M4 – Đánh giá & đạo đức" "$KHANH"
issue "Đánh giá đạo đức + công bằng theo nhóm; quyết định công khai dữ liệu" "docs/07, notebook 05" "docs" "M4 – Đánh giá & đạo đức" "$TRANG"
issue "Bổ sung prompt log của nhóm + hoàn thiện AI_USAGE_DECLARATION" "prompts/, docs/AI_USAGE_DECLARATION.md" "ai-log" "M5 – Cuối kỳ" "$TRANG"
issue "Sửa báo cáo tổng hợp theo docs/02 mục 4.5; viết báo cáo cuối kỳ" "reports/" "docs" "M5 – Cuối kỳ" "$KHANH"
issue "Viết phản tư cá nhân" "docs/08 phần B" "docs" "M5 – Cuối kỳ" ""
issue "Đóng gói Release v1.0.0" "releases/README.md" "task" "M5 – Cuối kỳ" "$KHANH"
echo "Xong. Tạo Project board (Kanban) trên web: tab Projects → New project → Board, cột To Do / In Progress / Review / Done, rồi thêm các Issue."
