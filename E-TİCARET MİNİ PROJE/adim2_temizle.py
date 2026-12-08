from pathlib import Path
import pandas as pd

# 1. Ham veriyi oku
df = pd.read_csv("data/satis_verisi.csv")
print(f"Başlangıç satır sayısı: {len(df)}")

# 2. Sorunları tespit et
eksik_fiyat = df["Fiyat"].isna().sum()
tekrar_satir = df.duplicated().sum()
negatif_adet = (df["Adet"] <= 0).sum()

print(f"Eksik fiyat sayısı: {eksik_fiyat}")
print(f"Tekrar eden satır sayısı: {tekrar_satir}")
print(f"Negatif veya sıfır adet sayısı: {negatif_adet}")

# 3. Temizleme işlemleri
df_temiz = df.drop_duplicates().copy()

# Eksik fiyatları aynı ürünün medyan fiyatıyla doldur (kalan varsa genel medyan)
urun_medyan = df_temiz.groupby("Urun")["Fiyat"].transform("median")
df_temiz["Fiyat"] = df_temiz["Fiyat"].fillna(urun_medyan).fillna(df_temiz["Fiyat"].median())

# Negatif veya sıfır adetli hatalı kayıtları çıkar
df_temiz = df_temiz[df_temiz["Adet"] > 0].copy()

# Tarih sütununu datetime tipine çevir
df_temiz["Tarih"] = pd.to_datetime(df_temiz["Tarih"])

# Temiz veriyi kaydet
Path("data").mkdir(exist_ok=True)
df_temiz.to_csv("data/satis_verisi_temiz.csv", index=False)

print(f"Temizlik sonrası satır sayısı: {len(df_temiz)}")
print("Kalan eksik değerler:\n", df_temiz.isna().sum())