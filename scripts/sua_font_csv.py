import os
import pandas as pd

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # thư mục gốc repo
csv_path = os.path.join(GOC, "data", "dictionary", "tu_dien_bien_hn12_eye.csv")

df_dict = pd.read_csv(csv_path)
df_dict["Nhan_Tieng_Han"] = df_dict["Nhan_Tieng_Han"].apply(
    lambda x: x.encode("latin1").decode("utf-8") if isinstance(x, str) else x
)
df_dict.to_csv(csv_path, index=False, encoding="utf-8-sig")
print("Đã sửa lỗi font tiếng Hàn cho tu_dien_bien_hn12_eye.csv!")