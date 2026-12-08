from pathlib import Path
import numpy as np
import pandas as pd

np.random.seed(42)

Path("data").mkdir(exist_ok=True)
csv_path = Path("data/satis_verisi.csv")

n = 250
urunler = [
    ("Kablosuz Kulaklık", "Elektronik", 1200.0, 750.0),
    ("Akıllı Saat", "Elektronik", 2500.0, 1600.0),
    ("Kahve Makinesi", "Ev & Yaşam", 3100.0, 2000.0),
    ("Nevresim Takımı", "Ev & Yaşam", 850.0, 420.0),
    ("Spor Ayakkabı", "Giyim", 1450.0, 800.0),
    ("Kot Pantolon", "Giyim", 700.0, 350.0),
    ("Parfüm 100ml", "Kozmetik", 1600.0, 680.0),
    ("Cilt Bakım Kremi", "Kozmetik", 550.0, 220.0),
    ("Roman Seti", "Kitap", 400.0, 190.0),
]
sehirler = ["İstanbul", "Ankara", "İzmir", "Bursa", "Antalya", "Adana"]
tarihler = pd.date_range("2026-01-01", "2026-10-31", freq="D")

secilen_idx = np.random.randint(0, len(urunler), size=n)
df_ham = pd.DataFrame({
    "SiparisID": [f"SIP-{1000 + i}" for i in range(1, n + 1)],
    "Tarih": np.random.choice(tarihler, size=n).astype("datetime64[D]").astype(str),
    "Urun": [urunler[i][0] for i in secilen_idx],
    "Kategori": [urunler[i][1] for i in secilen_idx],
    "Fiyat": np.round(np.array([urunler[i][2] for i in secilen_idx]) * np.random.uniform(0.95, 1.08, size=n), 2),
    "Adet": np.random.randint(1, 8, size=n),
    "Maliyet": np.round(np.array([urunler[i][3] for i in secilen_idx]) * np.random.uniform(0.95, 1.05, size=n), 2),
    "Sehir": np.random.choice(sehirler, size=n, p=[0.38, 0.20, 0.16, 0.10, 0.09, 0.07]),
})

# Adım 2 için bilerek eksik fiyat, negatif adet ve tekrar satır ekleyelim
df_ham.loc[np.random.choice(df_ham.index, 5, replace=False), "Fiyat"] = np.nan
df_ham.loc[np.random.choice(df_ham.index, 4, replace=False), "Adet"] = -2
df_ham = pd.concat([df_ham, df_ham.iloc[[0, 1, 2]]], ignore_index=True)

df_ham.to_csv(csv_path, index=False)

# --- İNCELEME ---
df = pd.read_csv(csv_path)

print("--- İLK 5 KAYIT ---")
print(df.head())

print("\n--- SON 5 KAYIT ---")
print(df.tail())

print("\n--- SÜTUN BİLGİLERİ ---")
print(df.info())

print("\n--- TEMEL İSTATİSTİKLER ---")
print(df.describe())

