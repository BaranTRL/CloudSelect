import tkinter as tk

import pandas as pd

from main import HIZMETLER, KLASOR, katmanlari_say, model_oner


LACIVERT = "#132944"
YESIL = "#006E64"
ACIK = "#EAF1F6"
SORULAR = [
    "Uzaktan erişilen bir masaüstü gerekiyor mu?",
    "Hazır bir uygulama yeterli mi?",
    "Sanal sunucunun işletim sistemini yönetmek istiyor musunuz?",
    "Yalnızca bir olayla tetiklenen kısa bir fonksiyon mu çalışacak?",
]


BILGI = {
    "DaaS": ("Desktop", "Masaüstü hizmeti", "IaaS",
             "Önceliğiniz sanal sunucu kurmaktan çok, çalışanlara hazır bir masaüstü sunmak."),
    "SaaS": ("Software", "Yazılım hizmeti", "PaaS",
             "PaaS üzerinde kendi uygulamanızı yayımlarsınız. Burada hazır bir uygulama yeterli."),
    "IaaS": ("Infrastructure", "Altyapı hizmeti", "PaaS",
             "PaaS’ta işletim sistemini sağlayıcı yönetir. Siz bu kontrolü kendiniz istiyorsunuz."),
    "FaaS": ("Function", "Fonksiyon hizmeti", "PaaS",
             "Ürün fotoğrafı yüklenince onu küçültmek için tek bir fonksiyon yeterli. Tüm siteyi yayımlamanız gerekmiyor."),
    "PaaS": ("Platform", "Platform hizmeti", "FaaS",
             "Kulüp etkinlikleri gibi sürekli kullanılan bir uygulama yayımlayacağınızı varsayıyoruz."),
}


def gorevler(model, taraf):
    satir = tablo.loc[model]
    adlar = []
    for katman, sorumlu in satir.items():
        if sorumlu == taraf:
            if katman == "Uygulama" and model in ("PaaS", "FaaS"):
                katman = "Uygulama kodu"
            if katman == "Sunucu":
                katman = "Fiziksel sunucu"
            adlar.append(katman)
    return ", ".join(adlar)


def guncelle():
    secimler = [cevap.get() for cevap in cevaplar]
    tamam = 4 - secimler.count(-1)
    ilerleme.config(text=f"{tamam} / 4 soru yanıtlandı")
    for dugme, cevap, deger, metin in secenekler:
        if cevap.get() == deger:
            dugme.config(text="✓ " + metin, bg=YESIL, fg="white")
        else:
            dugme.config(text=metin, bg=ACIK, fg=LACIVERT)
    if tamam < 4:
        detay.pack_forget()
        bilgi.config(text=f"Öneriyi görmek için kalan {4 - tamam} soruyu yanıtlayın.")
        bilgi.pack(anchor="w", pady=18)
        return
    bilgi.pack_forget()
    model, neden = model_oner(*secimler)
    ad, turkce, alternatif, fark = BILGI[model]
    sonuc.config(text=model)
    baslik_tr.config(text=turkce)
    baslik_en.config(text=ad + " as a Service")
    gerekce.config(text=neden)
    ornek.config(text="Örnek  ·  " + HIZMETLER[model])
    sayi = sayilar[model]
    katman.config(text=f"Yönettiğiniz katmanlar    {sayi} / 6")
    for i, parca in enumerate(parcalar):
        parca.config(bg=NANE if i < sayi else "#526C85")
    musteri.config(text=gorevler(model, "Müşteri"))
    saglayici.config(text=gorevler(model, "Sağlayıcı"))
    karsilastirma.config(text=f"Neden {alternatif} değil?")
    aciklama.config(text=fark)
    detay.pack(fill="x")


def sifirla():
    for cevap in cevaplar:
        cevap.set(-1)
    guncelle()


def px(deger):
    return round(deger * olcek)


def yazi(alan, metin="", boy=16, kalin=False, renk="white", bosluk=0):
    font = ("Segoe UI", -px(boy), "bold" if kalin else "normal")
    etiket = tk.Label(alan, text=metin, font=font, fg=renk, bg=alan["bg"],
                      anchor="w", justify="left", wraplength=px(418), padx=px(0), pady=px(0))
    etiket.pack(fill="x", pady=(px(bosluk), 0))
    return etiket


def rol(ad):
    satir = tk.Frame(detay, bg=LACIVERT)
    satir.pack(fill="x", pady=(px(8), 0))
    tk.Label(satir, text=ad, bg=LACIVERT, fg=NANE, width=10, anchor="nw",
             font=("Segoe UI", -px(15), "bold")).pack(side="left", anchor="n")
    etiket = yazi(satir, boy=15)
    etiket.config(wraplength=px(323))
    return etiket


if __name__ == "__main__":
    tablo = pd.read_csv(KLASOR / "data" / "servis_modelleri.csv", index_col="Model")
    sayilar = katmanlari_say(tablo)
    NANE = "#93E4D6"
    pencere = tk.Tk()
    pencere.title("CloudSelect • Servis modeli karar aracı")
    pencere.configure(bg=ACIK)
    olcek = min(1.45, pencere.winfo_screenwidth() / 1130, pencere.winfo_screenheight() / 790)
    pencere.minsize(px(1030), px(655))
    pencere.geometry(f"{px(1090)}x{px(680)}")
    kutu = tk.Frame(pencere, bg=ACIK)
    kutu.place(relx=0.5, rely=0.5, anchor="center")
    ust = tk.Frame(kutu, bg=ACIK)
    ust.pack(fill="x", pady=(0, px(14)))
    ilerleme = tk.Label(ust, bg=ACIK, fg="#425973", font=("Segoe UI", -px(15)))
    ilerleme.pack(side="right")
    yazi(ust, "☁  CloudSelect", 25, True, LACIVERT)
    sol = tk.Frame(kutu, bg="white", width=px(525), height=px(589), padx=px(30), pady=px(23))
    sol.pack(side="left")
    sol.pack_propagate(False)
    baslik = tk.Frame(sol, bg="white")
    baslik.pack(fill="x")
    tk.Button(baslik, text="↺  Sıfırla", command=sifirla, relief="flat", bg="white",
              fg=YESIL, font=("Segoe UI", -px(15), "bold"), cursor="hand2").pack(side="right")
    yazi(baslik, "İhtiyaçlarınız", 23, True, LACIVERT)
    cevaplar = []
    secenekler = []
    for sira, soru in enumerate(SORULAR, start=1):
        cevap = tk.IntVar(value=-1)
        cevaplar.append(cevap)
        satir = tk.Frame(sol, bg="white")
        satir.pack(fill="x", expand=True)
        tk.Label(satir, text=f"{sira:02}", bg="white", fg=YESIL,
                 font=("Segoe UI", -px(14), "bold")).pack(side="left", anchor="n", padx=(0, px(10)))
        icerik = tk.Frame(satir, bg="white")
        icerik.pack(side="left")
        yazi(icerik, soru, 16, True, LACIVERT)
        butonlar = tk.Frame(icerik, bg="white")
        butonlar.pack(anchor="w", pady=(px(10), 0))
        for metin, deger in [("Evet", 1), ("Hayır", 0)]:
            dugme = tk.Radiobutton(butonlar, variable=cevap, value=deger, indicatoron=False,
                                   command=guncelle, width=11, pady=px(8), selectcolor=YESIL,
                                   activebackground="#08776C", activeforeground="white",
                                   font=("Segoe UI", -px(15), "bold"), cursor="hand2",
                                   relief="flat", borderwidth=0, takefocus=True)
            dugme.pack(side="left", padx=(0, px(10)))
            secenekler.append((dugme, cevap, deger, metin))
        if sira < 4:
            tk.Frame(sol, bg="#DEE7ED", height=px(1)).pack(fill="x")

    sag = tk.Frame(kutu, bg=LACIVERT, width=px(490), height=px(589), padx=px(32), pady=px(26))
    sag.pack(side="right")
    sag.pack_propagate(False)
    yazi(sag, "ÖNERİLEN MODEL", 14, True, NANE)
    bilgi = tk.Label(sag, bg=LACIVERT, fg="white", font=("Segoe UI", -px(16)))
    detay = tk.Frame(sag, bg=LACIVERT)
    sonuc = yazi(detay, boy=46, kalin=True)
    baslik_tr = yazi(detay, boy=17, kalin=True)
    baslik_en = yazi(detay, renk="#C2D6E6")
    gerekce = yazi(detay, boy=17, bosluk=14)
    ornek = yazi(detay, "", 16, True, NANE, 12)
    tk.Frame(detay, bg="#456079", height=px(1)).pack(fill="x", pady=px(16))
    katman = yazi(detay, kalin=True)
    cubuk = tk.Frame(detay, bg=LACIVERT)
    cubuk.pack(fill="x", pady=(px(11), px(6)))
    parcalar = []
    for i in range(6):
        parca = tk.Frame(cubuk, height=px(8))
        parca.pack(side="left", expand=True, fill="x", padx=px(2))
        parcalar.append(parca)
    musteri = rol("Siz")
    saglayici = rol("Sağlayıcı")
    tk.Frame(detay, bg="#456079", height=px(1)).pack(fill="x", pady=px(16))
    karsilastirma = yazi(detay, kalin=True)
    aciklama = yazi(detay, renk="#DFEDF7", bosluk=5)
    guncelle()
    pencere.mainloop()
