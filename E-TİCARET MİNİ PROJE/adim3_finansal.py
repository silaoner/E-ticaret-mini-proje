from pathlib import Path
import numpy as np
import pandas as pd

df = pd.read_csv("data/satis_verisi_temiz.csv")

# NumPy dizilerine dönüştürme
fiyat = df["Fiyat"].to_numpy()
adet = df["Adet"].to_numpy()
maliyet = df["Maliyet"].to_numpy()

# Sipariş bazlı finansal hesaplamalar
toplam_gelir = np.round(fiyat * adet, 2)
toplam_maliyet = np.round(maliyet * adet, 2)
net_kar = np.round(toplam_gelir - toplam_maliyet, 2)
kar_marji = np.round((net_kar / toplam_gelir) * 100, 2)

df["ToplamGelir"] = toplam_gelir
df["ToplamMaliyet"] = toplam_maliyet
df["NetKar"] = net_kar
df["KarMarji_Yuzde"] = kar_marji

# NumPy ile özet istatistikler
print("=== GELİR İSTATİSTİKLERİ (NUMPY) ===")
print(f"Toplam Gelir: {np.sum(toplam_gelir):,.2f} TL")
print(f"Ortalama Sipariş Geliri: {np.mean(toplam_gelir):,.2f} TL")
print(f"Gelir Standart Sapması: {np.std(toplam_gelir):,.2f} TL")
yuzdelikler = np.percentile(toplam_gelir, [25, 50, 75, 90])
print(f"Gelir Yüzdelikleri (%25, %50/Medyan, %75, %90): {np.round(yuzdelikler, 2)}")

print("\n=== KÂR İSTATİSTİKLERİ (NUMPY) ===")
print(f"Toplam Net Kâr: {np.sum(net_kar):,.2f} TL")
print(f"Ortalama Net Kâr: {np.mean(net_kar):,.2f} TL")
print(f"Net Kâr Standart Sapması: {np.std(net_kar):,.2f} TL")
print(f"Ortalama Kâr Marjı: %{np.mean(kar_marji):.2f}")

# Sonraki adımlar için kaydedelim
Path("data").mkdir(exist_ok=True)
df.to_csv("data/satis_verisi_finansal.csv", index=False)