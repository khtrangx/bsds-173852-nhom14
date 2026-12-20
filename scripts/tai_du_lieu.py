"""Lấy tệp gốc KNHANES 2012 (hn12_eye.sav) vào data/raw/ và kiểm tra tệp.

Cổng KDCA yêu cầu đăng nhập và đồng ý điều khoản trước khi tải, nên bước tải
phải làm bằng tay trên trình duyệt. Script này lo phần còn lại:

  1. Mở trang tải dữ liệu thô của KDCA và in hướng dẫn.
  2. Tìm tệp vừa tải (trong thư mục Downloads hoặc đường dẫn bạn đưa vào),
     giải nén nếu là .zip, chép vào data/raw/hn12_eye.sav.
  3. Kiểm tra tệp: đọc được, đúng 7.444 dòng, đủ các biến cần cho phân tích,
     và ghi/so mã SHA-256 vào data/hn12_eye.sav.sha256.
  4. (Tuỳ chọn, --chay) chạy toàn bộ pipeline trong scripts/ theo thứ tự.

Không lưu tài khoản hay mật khẩu nào. Tệp .sav đã bị chặn trong .gitignore.

Cách dùng (từ thư mục gốc repo):
  python scripts/tai_du_lieu.py                      # mở trang, chờ bạn tải, tự tìm tệp
  python scripts/tai_du_lieu.py ~/Downloads/HN12_EYE.zip   # đã có tệp
  python scripts/tai_du_lieu.py --chi-kiem-tra       # chỉ kiểm tra tệp đã có trong data/raw
  python scripts/tai_du_lieu.py --chay               # kiểm tra xong chạy luôn pipeline
"""
import argparse
import glob
import hashlib
import os
import shutil
import subprocess
import sys
import time
import webbrowser
import zipfile

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # thư mục gốc repo
THU_MUC_THO = os.path.join(GOC, "data", "raw")
FILE_SAV = os.path.join(THU_MUC_THO, "hn12_eye.sav")
FILE_SHA = os.path.join(GOC, "data", "hn12_eye.sav.sha256")
TRANG_TAI = "https://knhanes.kdca.go.kr/knhanes/rawDataDwnld/rawDataDwnld.do"

SO_DONG = 7444
BIEN_CAN = ["ID", "ID_fam", "year", "region", "town_t", "sex", "age", "incm", "ho_incm", "edu", "occp",
            "kstrata", "psu", "wt_itvex", "E_Q_EX", "E_Q_SUN", "E_Q_FAM", "E_PEO", "E_DES_dg", "E_DES_ds",
            "E_VS_MYO", "E_VS_HYPER", "E_VS_AST", "E_VS_TY"]

# Thứ tự chạy pipeline (xem scripts/README.md)
PIPELINE = ["doc_du_lieu.py", "sua_font_csv.py", "kiem_tra_du_lieu_tho.py", "lam_sach_du_lieu.py",
            "chot_du_lieu_moi.py", "tao_codebook.py", "phan_tich_co_trong_so.py", "bang_bieu_do_thi.py"]

HUONG_DAN = f"""
Hướng dẫn tải hn12_eye.sav từ KDCA
----------------------------------
1. Mở {TRANG_TAI}
   (script sẽ thử mở giúp bạn trên trình duyệt).
2. Đăng nhập hoặc đăng ký tài khoản (회원가입), đồng ý điều khoản sử dụng dữ liệu:
   chỉ dùng cho nghiên cứu, không tái định danh, không phân phối lại.
3. Chọn năm 2012 (제5기 3차년도), phần dữ liệu khám mắt (안검사, tệp HN12_EYE),
   định dạng SPSS (.sav), rồi tải về.
4. Để nguyên tệp trong thư mục Downloads (hoặc chạy lại script kèm đường dẫn tệp).
Giao diện trang có thể thay đổi; nếu tên mục khác, tìm tệp có tên HN12_EYE.
"""


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for khoi in iter(lambda: f.read(1 << 20), b""):
            h.update(khoi)
    return h.hexdigest()


def tim_tep_da_tai():
    """Tìm hn12_eye*.sav hoặc *.zip mới nhất trong các thư mục tải về thường gặp."""
    thu_muc = [os.path.join(os.path.expanduser("~"), "Downloads"),
               os.path.join(os.path.expanduser("~"), "Tải xuống"),
               os.path.join(os.path.expanduser("~"), "Desktop")]
    ung_vien = []
    for d in thu_muc:
        for mau in ("*.sav", "*.zip", "*.SAV", "*.ZIP"):
            for p in glob.glob(os.path.join(d, mau)):
                if "hn12_eye" in os.path.basename(p).lower():
                    ung_vien.append(p)
    return max(ung_vien, key=os.path.getmtime) if ung_vien else None


def lay_sav(nguon):
    """Chép (hoặc giải nén) tệp nguồn thành data/raw/hn12_eye.sav."""
    os.makedirs(THU_MUC_THO, exist_ok=True)
    if nguon.lower().endswith(".zip"):
        with zipfile.ZipFile(nguon) as z:
            ten = [n for n in z.namelist() if n.lower().endswith(".sav") and "hn12_eye" in n.lower()]
            if not ten:
                raise SystemExit(f"Trong {nguon} không có tệp hn12_eye*.sav. Các tệp có: {z.namelist()}")
            with z.open(ten[0]) as vao, open(FILE_SAV, "wb") as ra:
                shutil.copyfileobj(vao, ra)
        print(f"Đã giải nén {ten[0]} → {os.path.relpath(FILE_SAV, GOC)}")
    elif nguon.lower().endswith(".sav"):
        if os.path.abspath(nguon) != os.path.abspath(FILE_SAV):
            shutil.copyfile(nguon, FILE_SAV)
        print(f"Đã chép {nguon} → {os.path.relpath(FILE_SAV, GOC)}")
    else:
        raise SystemExit(f"Không nhận dạng được tệp: {nguon} (cần .sav hoặc .zip)")


def kiem_tra():
    if not os.path.exists(FILE_SAV):
        raise SystemExit(f"Chưa có {os.path.relpath(FILE_SAV, GOC)}. Chạy lại script không kèm tuỳ chọn để tải.")
    try:
        import pyreadstat
    except ImportError:
        raise SystemExit("Thiếu thư viện đọc .sav. Gõ:  pip install pyreadstat")

    loi = []
    df, _ = pyreadstat.read_sav(FILE_SAV, encoding="latin1")
    cot = {c.lower() for c in df.columns}
    if len(df) != SO_DONG:
        loi.append(f"số dòng là {len(df)}, mong đợi {SO_DONG}")
    thieu = [b for b in BIEN_CAN if b.lower() not in cot]
    if thieu:
        loi.append(f"thiếu biến: {', '.join(thieu)}")
    cot_nam = next((c for c in df.columns if c.lower() == "year"), None)
    if cot_nam is not None and set(df[cot_nam].dropna().unique()) != {2012}:
        loi.append(f"biến year không chỉ có 2012: {sorted(df[cot_nam].dropna().unique())[:5]}")

    ma = sha256(FILE_SAV)
    if os.path.exists(FILE_SHA):
        ma_cu = open(FILE_SHA, encoding="utf-8").read().split()[0]
        if ma != ma_cu:
            loi.append(f"SHA-256 khác bản nhóm đã ghi ({ma_cu[:12]}…): có thể là phiên bản tệp khác")
    else:
        with open(FILE_SHA, "w", encoding="utf-8") as f:
            f.write(f"{ma}  hn12_eye.sav\n")
        print(f"Đã ghi mã SHA-256 vào {os.path.relpath(FILE_SHA, GOC)} (nên commit tệp này để cả nhóm so).")

    print(f"Tệp: {os.path.relpath(FILE_SAV, GOC)}  |  {len(df)} dòng × {df.shape[1]} biến  |  SHA-256 {ma[:16]}…")
    if loi:
        print("KHÔNG ĐẠT:")
        for l in loi:
            print("  -", l)
        raise SystemExit(1)
    print("ĐẠT: tệp gốc dùng được cho pipeline.")


def chay_pipeline():
    for s in PIPELINE:
        print(f"\n=== {s} ===")
        r = subprocess.run([sys.executable, os.path.join(GOC, "scripts", s)], cwd=GOC)
        if r.returncode:
            raise SystemExit(f"Dừng: {s} lỗi (mã {r.returncode}).")
    print("\nXong pipeline. Xem kết quả trong data/ và reports/tables/.")


def main():
    ap = argparse.ArgumentParser(description="Lấy và kiểm tra tệp KNHANES 2012 hn12_eye.sav")
    ap.add_argument("tep", nargs="?", help="đường dẫn tệp .sav hoặc .zip đã tải (bỏ trống để tự tìm)")
    ap.add_argument("--chi-kiem-tra", action="store_true", help="chỉ kiểm tra data/raw/hn12_eye.sav")
    ap.add_argument("--chay", action="store_true", help="kiểm tra xong thì chạy toàn bộ pipeline")
    ap.add_argument("--khong-mo-trinh-duyet", action="store_true")
    a = ap.parse_args()

    if not a.chi_kiem_tra:
        if a.tep:
            lay_sav(os.path.expanduser(a.tep))
        elif os.path.exists(FILE_SAV):
            print(f"Đã có {os.path.relpath(FILE_SAV, GOC)}, bỏ qua bước tải.")
        else:
            nguon = tim_tep_da_tai()
            if not nguon:
                print(HUONG_DAN)
                if not a.khong_mo_trinh_duyet:
                    webbrowser.open(TRANG_TAI)
                input("Tải xong thì bấm Enter để script tìm tệp trong Downloads... ")
                for _ in range(10):
                    nguon = tim_tep_da_tai()
                    if nguon:
                        break
                    time.sleep(3)
            if not nguon:
                raise SystemExit("Không thấy tệp hn12_eye*.sav/.zip. Chạy lại kèm đường dẫn: "
                                 "python scripts/tai_du_lieu.py <đường dẫn tệp>")
            lay_sav(nguon)

    kiem_tra()
    if a.chay:
        chay_pipeline()


if __name__ == "__main__":
    main()
