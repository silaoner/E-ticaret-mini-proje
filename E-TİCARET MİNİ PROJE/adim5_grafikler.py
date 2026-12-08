from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial Unicode MS"]
plt.rcParams["axes.unicode_minus"] = False

df = pd.read_csv("data/satis_verisi_finansal.csv")
df["Tarih"] = pd.to_datetime(df["Tarih"])
df["Ay"] = df["Tarih"].dt.to_period("M").astype(str)

kat_gelir = df.groupby("Kategori")["ToplamGelir"].sum().sort_values(ascending=True)
ay_ozet = df.groupby("Ay").agg(
    ToplamGelir=("ToplamGelir", "sum"),
    NetKar=("NetKar", "sum"),
).sort_index()

fig, axes = plt.subplots(2, 2, figsize=(15, 11))
fig.suptitle("E-Ticaret Satış Analiz Grafikleri", fontsize=16, fontweight="bold", y=0.98)

# 1. Kategorilere göre toplam gelir (Çubuk grafik)
bars = axes[0, 0].barh(kat_gelir.index, kat_gelir.values, color="#2E86AB")
axes[0, 0].set_title("1. Kategorilere Göre Toplam Gelir (TL)", fontsize=12, fontweight="bold")
axes[0, 0].set_xlabel("Toplam Gelir (TL)")
axes[0, 0].grid(axis="x", linestyle="--", alpha=0.5)
for bar in bars:
    w = bar.get_width()
    axes[0, 0].text(w + 5000, bar.get_y() + bar.get_height() / 2, f"{w:,.0f}", va="center", fontsize=9)
axes[0, 0].set_xlim(0, kat_gelir.max() * 1.18)

# 2. Aylara göre satış değişimi (Çizgi grafik)
axes[0, 1].plot(ay_ozet.index, ay_ozet["ToplamGelir"], marker="o", linewidth=2.2, color="#F18F01", label="Toplam Gelir")
axes[0, 1].plot(ay_ozet.index, ay_ozet["NetKar"], marker="s", linewidth=2, linestyle="--", color="#2A9D8F", label="Net Kâr")
axes[0, 1].set_title("2. Aylara Göre Satış ve Net Kâr Değişimi", fontsize=12, fontweight="bold")
axes[0, 1].set_ylabel("Tutar (TL)")
axes[0, 1].tick_params(axis="x", rotation=45)
axes[0, 1].grid(True, linestyle="--", alpha=0.5)
axes[0, 1].legend()

# 3. Kategorilerin satış payı (Pasta grafik)
axes[1, 0].pie(
    kat_gelir.values,
    labels=kat_gelir.index,
    autopct="%1.1f%%",
    startangle=140,
    wedgeprops={"edgecolor": "white", "linewidth": 1.2},
)
axes[1, 0].set_title("3. Kategorilerin Toplam Gelir Payı (%)", fontsize=12, fontweight="bold")

# 4. Fiyat ve satış adedi ilişkisi (Scatter grafik)
for kat, grp in df.groupby("Kategori"):
    axes[1, 1].scatter(grp["Fiyat"], grp["Adet"], label=kat, alpha=0.75, s=50)
axes[1, 1].set_title("4. Birim Fiyat ve Satış Adedi İlişkisi", fontsize=12, fontweight="bold")
axes[1, 1].set_xlabel("Birim Fiyat (TL)")
axes[1, 1].set_ylabel("Satış Adedi")
axes[1, 1].grid(True, linestyle="--", alpha=0.5)
axes[1, 1].legend(title="Kategori", fontsize=8.5)

plt.tight_layout(rect=[0, 0, 1, 0.95])
Path("cikti").mkdir(exist_ok=True)
cikti_yolu = "cikti/satis_grafikleri.png"
plt.savefig(cikti_yolu, dpi=180)
plt.close()
print(f"Grafik kaydedildi: {cikti_yolu}")