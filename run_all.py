"""Chạy lại toàn bộ phân tích từ đầu đến cuối bằng một lệnh:  python run_all.py

Thực thi tuần tự các notebook (01 -> 05) tại chỗ, ghi đè kết quả trong reports/tables và reports/figures.
Mọi bước ngẫu nhiên dùng seed = 42 (src/khomat/variables.py: RANDOM_SEED)."""
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NOTEBOOKS = sorted((ROOT / "notebooks").glob("[0-9][0-9]_*.ipynb"))

for nb in NOTEBOOKS:
    t0 = time.time()
    print(f"==> {nb.name}", flush=True)
    subprocess.run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute", "--inplace",
                    "--ExecutePreprocessor.timeout=3600", str(nb)], check=True, cwd=ROOT)
    print(f"    xong sau {time.time() - t0:.0f} giây", flush=True)
print("Hoàn tất. Kết quả: reports/tables/, reports/figures/")
