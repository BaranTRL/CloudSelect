from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


KLASOR = Path(__file__).resolve().parent


def katmanlari_say(tablo):
    musteri = tablo == "Müşteri"
    return musteri.sum(axis=1)


def grafik_kaydet(sayilar, dosya):
    grafik = sayilar.plot.bar(color="#176B87", rot=0)
    grafik.set_title("Müşterinin yönettiği katmanlar")
    grafik.set_ylabel("Katman sayısı")
    grafik.set_yticks(range(7))
    plt.tight_layout()
    plt.savefig(dosya, dpi=180)
    plt.close()


if __name__ == "__main__":
    tablo = pd.read_csv(KLASOR / "data" / "servis_modelleri.csv", index_col="Model")
    sayilar = katmanlari_say(tablo)
    cikti = KLASOR / "outputs"
    cikti.mkdir(exist_ok=True)
    sayilar.to_csv(cikti / "katman_analizi.csv", header=["Müşteri Katman Sayısı"], encoding="utf-8-sig")
    grafik_kaydet(sayilar, cikti / "servis_karsilastirma.png")
    print(sayilar)
