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


def model_oner(masaustu, hazir, sunucu, olay):
    if masaustu:
        return "DaaS", "Çalışanlara uzaktan erişilen bir masaüstü gerekiyor."
    if hazir:
        return "SaaS", "Hazır yazılım ihtiyacı karşılıyor."
    if sunucu:
        return "IaaS", "Sanal sunucunun işletim sistemini siz yönetmek istiyorsunuz."
    if olay:
        return "FaaS", "Bir olay gerçekleştiğinde kısa bir fonksiyon çalışacak."
    return "PaaS", "Kendi uygulamanızı işletim sistemini yönetmeden yayınlayabilirsiniz."


def evet_mi(soru):
    while True:
        cevap = input(soru + " (e/h): ").strip().lower()
        if cevap in ("e", "evet", "h", "hayır", "hayir"):
            return cevap in ("e", "evet")
        print("Lütfen e veya h yazın.")


def senaryolari_calistir():
    # Sütun sırası: senaryo, masaüstü, hazır yazılım, sunucu yönetimi, olay.
    senaryolar = [
        ("Uzaktan çalışan ekip", True, False, False, False),
        ("Hazır muhasebe programı", False, True, False, False),
        ("Özel işletim sistemi ayarlı oyun sunucusu", False, False, True, False),
        ("Yüklenen fotoğrafı küçültme", False, False, False, True),
        ("Yönetilen platformda okul sitesi", False, False, False, False),
    ]
    sonuclar = []
    for ad, masaustu, hazir, sunucu, olay in senaryolar:
        model, neden = model_oner(masaustu, hazir, sunucu, olay)
        sonuclar.append([ad, model, neden])
    return pd.DataFrame(sonuclar, columns=["Senaryo", "Model", "Gerekçe"])


if __name__ == "__main__":
    tablo = pd.read_csv(KLASOR / "data" / "servis_modelleri.csv", index_col="Model")
    sayilar = katmanlari_say(tablo)
    cikti = KLASOR / "outputs"
    cikti.mkdir(exist_ok=True)
    sayilar.to_csv(cikti / "katman_analizi.csv", header=["Müşteri Katman Sayısı"], encoding="utf-8-sig")
    grafik_kaydet(sayilar, cikti / "servis_karsilastirma.png")
    print(sayilar)
    sonuclar = senaryolari_calistir()
    sonuclar.to_csv(cikti / "senaryo_sonuclari.csv", index=False, encoding="utf-8-sig")
    print(sonuclar.to_string(index=False))

    if evet_mi("Kendi ihtiyacınız için öneri ister misiniz?"):
        masaustu = evet_mi("Uzaktan erişilen bir masaüstü gerekiyor mu?")
        hazir = evet_mi("Hazır bir uygulama yeterli mi?")
        sunucu = evet_mi("Sanal sunucunun işletim sistemini yönetmek istiyor musunuz?")
        olay = evet_mi("Yalnızca bir olayla tetiklenen kısa bir fonksiyon mu çalışacak?")
        model, neden = model_oner(masaustu, hazir, sunucu, olay)
        print("Önerilen model:", model)
        print("Gerekçe:", neden)
