import pandas as pd

df = pd.read_csv("data/satis_verisi_finansal.csv")
df["Tarih"] = pd.to_datetime(df["Tarih"])
df["Ay"] = df["Tarih"].dt.to_period("M").astype(str)

# 1. Kategori bazlı analiz
kat_ozet = df.groupby("Kategori").agg(
    SiparisSayisi=("SiparisID", "count"),
    ToplamAdet=("Adet", "sum"),
    ToplamGelir=("ToplamGelir", "sum"),
    NetKar=("NetKar", "sum"),
    OrtKarMarji=("KarMarji_Yuzde", "mean"),
).sort_values(by="NetKar", ascending=False)

print("=== KATEGORİ BAZLI ANALİZ ===")
print(kat_ozet.round(2))

# 2. Şehir bazlı analiz
sehir_ozet = df.groupby("Sehir").agg(
    SiparisSayisi=("SiparisID", "count"),
    ToplamAdet=("Adet", "sum"),
    ToplamGelir=("ToplamGelir", "sum"),
    NetKar=("NetKar", "sum"),
).sort_values(by="ToplamGelir", ascending=False)

print("\n=== ŞEHİR BAZLI ANALİZ ===")
print(sehir_ozet.round(2))

# 3. En kârlı ürünler
urun_ozet = df.groupby("Urun").agg(
    ToplamAdet=("Adet", "sum"),
    ToplamGelir=("ToplamGelir", "sum"),
    NetKar=("NetKar", "sum"),
).sort_values(by="NetKar", ascending=False)

print("\n=== EN KÂRLI İLK 5 ÜRÜN ===")
print(urun_ozet.head(5).round(2))

# 4. Aylık satış değişimi
ay_ozet = df.groupby("Ay").agg(
    SiparisSayisi=("SiparisID", "count"),
    ToplamGelir=("ToplamGelir", "sum"),
    NetKar=("NetKar", "sum"),
).sort_index()

print("\n=== AYLIK SATIŞ ÖZETİ ===")
print(ay_ozet.round(2))