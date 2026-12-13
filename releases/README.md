# releases/

Các gói phát hành chính thức kèm mã nguồn đóng băng. Mỗi bản phát hành gồm: (1) tag Git, (2) GitHub Release, (3) tệp zip trong thư mục này
(tùy chọn, nếu dung lượng cho phép; GitHub Release tự đính kèm "Source code (zip)").

| Phiên bản | Mốc | Ghi chú phát hành |
|---|---|---|
| v1.0.0 | Cuối kỳ | [`v1.0.0/RELEASE_NOTES.md`](v1.0.0/RELEASE_NOTES.md) |
| `[v0.5.0]` | Giữa kỳ | `[NHÓM: nếu đã nộp giữa kỳ, tạo tag cho commit tương ứng]` |

## Cách tạo Release v1.0.0

```bash
# 1. Đảm bảo main đã merge mọi PR, CI xanh, đã chạy lại:
python run_all.py

# 2. Đóng gói mã nguồn đóng băng (tạo releases/v1.0.0/kho-mat-knhanes-2012-v1.0.0.zip)
python releases/make_release.py v1.0.0

# 3. Tag và đẩy tag
git tag -a v1.0.0 -m "Bản phát hành cuối kỳ"
git push origin v1.0.0

# 4. Tạo GitHub Release (hoặc trên web: Releases → Draft a new release → chọn tag v1.0.0)
gh release create v1.0.0 releases/v1.0.0/kho-mat-knhanes-2012-v1.0.0.zip \
  --title "v1.0.0 – Bản cuối kỳ" --notes-file releases/v1.0.0/RELEASE_NOTES.md
```

Lịch sử thay đổi: [`CHANGELOG.md`](CHANGELOG.md).
