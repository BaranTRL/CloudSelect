from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


KLASOR = Path(__file__).resolve().parent


def katmanlari_say(tablo):
    musteri = tablo == "Müşteri"
    return musteri.sum(axis=1)


def grafik_kaydet(sayilar, dosya):
    plt.rcParams["font.family"] = ["Segoe UI", "DejaVu Sans"]
    lacivert = "#132944"
    sekil = plt.figure(figsize=(8, 5.4), dpi=150)
    sekil.text(0.075, 0.90, "Müşterinin yönettiği katmanlar", fontsize=21, weight="bold", color=lacivert)
    sekil.text(0.075, 0.835, "Her modelde 6 katmandan kaçını müşteri yönetiyor?", fontsize=11, color="#486278")
    grafik = sekil.add_axes([0.09, 0.15, 0.855, 0.61])
    sutunlar = grafik.bar(sayilar.index, sayilar.values, width=0.53, color="#00786E")
    grafik.set_ylim(0, 6)
    grafik.set_yticks(range(7))
    grafik.set_axisbelow(True)
    grafik.grid(axis="y", color="#DFE8EB", linewidth=0.8)
    grafik.spines[:].set_visible(False)
    grafik.axhline(0, color="#9FB5C1", linewidth=1.6)
    grafik.tick_params(length=0, pad=9)
    plt.setp(grafik.get_xticklabels(), fontsize=13, weight="bold", color=lacivert)
    plt.setp(grafik.get_yticklabels(), fontsize=10, color="#486278")
    grafik.bar_label(sutunlar, padding=5, fontsize=17, weight="bold", color=lacivert)
    sekil.savefig(dosya)
    plt.close(sekil)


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


HIZMETLER = {
    "DaaS": "Windows 365",
    "SaaS": "Paraşüt",
    "IaaS": "Amazon EC2",
    "FaaS": "AWS Lambda",
    "PaaS": "Azure App Service",
}


def senaryolari_calistir():
    # Sıra: ad, ihtiyaç, masaüstü, hazır yazılım, işletim sistemi yönetimi, olay.
    senaryolar = [
        ("Mimarlık ofisi",
         "Mimarlar farklı şehirlerden aynı iş masaüstüne bağlanıp çizim araçlarına ve dosyalarına erişmek istiyor.",
         True, False, False, False),
        ("Butik mağaza",
         "Teknik ekibi olmayan bir butik, faturalarını ve gelir gider kayıtlarını hazır bir ön muhasebe uygulamasında tutmak istiyor.",
         False, True, False, False),
        ("Çok oyunculu oyun",
         "Oyun ekibi özel sunucu yazılımı kurmak ve performans için işletim sisteminin ayarlarını değiştirmek istiyor.",
         False, False, True, False),
        ("E-ticaret sitesi",
         "Satıcı yeni bir ürün fotoğrafı yüklediğinde kısa bir fonksiyon fotoğrafı otomatik olarak küçültecek.",
         False, False, False, True),
        ("Üniversite kulüpleri",
         "Üniversite ekibi etkinlik duyuruları ve kayıtlar için kendi web uygulamasını sunucu bakımıyla uğraşmadan yayımlamak istiyor.",
         False, False, False, False),
    ]
    sonuclar = []
    for ad, ihtiyac, masaustu, hazir, sunucu, olay in senaryolar:
        model, neden = model_oner(masaustu, hazir, sunucu, olay)
        cevaplar = []
        for cevap in (masaustu, hazir, sunucu, olay):
            cevaplar.append("Evet" if cevap else "Hayır")
        sonuclar.append([ad, ihtiyac, *cevaplar, model, neden, HIZMETLER[model]])
    sutunlar = ["Senaryo", "İhtiyaç", "Masaüstü", "Hazır yazılım", "İşletim sistemi yönetimi",
                "Olay", "Model", "Gerekçe", "Örnek hizmet"]
    return pd.DataFrame(sonuclar, columns=sutunlar)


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
    print(sonuclar[["Senaryo", "Model", "Örnek hizmet", "Gerekçe"]].to_string(index=False))

    if evet_mi("Kendi ihtiyacınız için öneri ister misiniz?"):
        masaustu = evet_mi("Uzaktan erişilen bir masaüstü gerekiyor mu?")
        hazir = evet_mi("Hazır bir uygulama yeterli mi?")
        sunucu = evet_mi("Sanal sunucunun işletim sistemini yönetmek istiyor musunuz?")
        olay = evet_mi("Yalnızca bir olayla tetiklenen kısa bir fonksiyon mu çalışacak?")
        model, neden = model_oner(masaustu, hazir, sunucu, olay)
        print("Önerilen model:", model)
        print("Gerekçe:", neden)
