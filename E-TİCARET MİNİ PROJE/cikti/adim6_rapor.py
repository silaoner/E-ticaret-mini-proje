from pathlib import Path
import pandas as pd

df = pd.read_csv("data/satis_verisi_finansal.csv")
df["Tarih"] = pd.to_datetime(df["Tarih"])
df["Ay"] = df["Tarih"].dt.to_period("M").astype(str)

kat_ozet = df.groupby("Kategori").agg(
    ToplamGelir=("ToplamGelir", "sum"),
    NetKar=("NetKar", "sum"),
    OrtKarMarji=("KarMarji_Yuzde", "mean"),
).sort_values(by="NetKar", ascending=False)

sehir_ozet = df.groupby("Sehir").agg(
    SiparisSayisi=("SiparisID", "count"),
    ToplamGelir=("ToplamGelir", "sum"),
    NetKar=("NetKar", "sum"),
).sort_values(by="ToplamGelir", ascending=True)

ay_ozet = df.groupby("Ay").agg(
    ToplamGelir=("ToplamGelir", "sum"),
    NetKar=("NetKar", "sum"),
).sort_values(by="ToplamGelir", ascending=False)

ilk_3_kat = kat_ozet.head(3)
en_dusuk_sehir = sehir_ozet.iloc[0]
en_yogun_aylar = ay_ozet.head(3)

rapor_metni = f"""# E-Ticaret Satış ve Kârlılık Analiz Raporu

## 1. En Kârlı Üç Kategori
{ilk_3_kat.round(2).to_markdown()}

## 2. En Düşük Performanslı Şehir
- **Şehir:** {sehir_ozet.index[0]}
- **Toplam Gelir:** {en_dusuk_sehir["ToplamGelir"]:,.2f} TL
- **Net Kâr:** {en_dusuk_sehir["NetKar"]:,.2f} TL
- **Sipariş Sayısı:** {int(en_dusuk_sehir["SiparisSayisi"])}
- **Öneri:** Bu bölgede hedefli kampanyalar, kargo avantajları veya ürün görünürlüğünü artıracak dijital aksiyonlar değerlendirilebilir.

## 3. Satışların Yoğunlaştığı Aylar
{en_yogun_aylar.round(2).to_markdown()}
"""

Path("cikti").mkdir(exist_ok=True)
rapor_yolu = Path("cikti/sonuc_raporu.md")
rapor_yolu.write_text(rapor_metni, encoding="utf-8")
print(f"Rapor oluşturuldu: {rapor_yolu}\n")
print(rapor_metni)








