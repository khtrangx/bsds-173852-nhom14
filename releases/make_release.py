"""Đóng gói mã nguồn đóng băng: python releases/make_release.py v1.0.0

Lấy mọi tệp đang được Git theo dõi (git ls-files) để gói đúng nội dung đã commit, trừ thư mục releases/ và tệp pptx/docx lớn nếu dùng --no-office."""
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
version = sys.argv[1] if len(sys.argv) > 1 else "v1.0.0"
skip_office = "--no-office" in sys.argv
files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines()
out_dir = ROOT / "releases" / version
out_dir.mkdir(parents=True, exist_ok=True)
out = out_dir / f"kho-mat-knhanes-2012-{version}.zip"
n = 0
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f in files:
        if f.startswith("releases/") and not f.endswith(("RELEASE_NOTES.md", "CHANGELOG.md")):
            continue
        if skip_office and f.endswith((".pptx", ".docx")):
            continue
        z.write(ROOT / f, f"kho-mat-knhanes-2012-{version}/{f}")
        n += 1
print(f"Đã tạo {out} ({n} tệp, {out.stat().st_size / 1e6:.1f} MB)")
