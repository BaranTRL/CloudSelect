import tkinter as tk

import pandas as pd

from main import KLASOR, katmanlari_say, model_oner


LACIVERT = "#132944"
YESIL = "#006E64"
ACIK = "#EAF1F6"
SORULAR = [
    "Uzaktan erişilen bir masaüstü gerekiyor mu?",
    "Hazır bir uygulama yeterli mi?",
    "Sanal sunucunun işletim sistemini yönetmek istiyor musunuz?",
    "Yalnızca bir olayla tetiklenen kısa bir fonksiyon mu çalışacak?",
]


def guncelle():
    secimler = [cevap.get() for cevap in cevaplar]
    tamam = 4 - secimler.count(-1)
    ilerleme.config(text=f"{tamam} / 4 soru yanıtlandı")
    if tamam < 4:
        sonuc.config(text="—")
        gerekce.config(text="Öneriyi görmek için dört soruyu yanıtlayın.")
        katman.config(text="")
        return
    model, neden = model_oner(*secimler)
    sonuc.config(text=model)
    gerekce.config(text=neden)
    katman.config(text=f"Yönettiğiniz katmanlar   {sayilar[model]} / 6")


def sifirla():
    for cevap in cevaplar:
        cevap.set(-1)
    guncelle()


if __name__ == "__main__":
    tablo = pd.read_csv(KLASOR / "data" / "servis_modelleri.csv", index_col="Model")
    sayilar = katmanlari_say(tablo)
    pencere = tk.Tk()
    pencere.title("CloudSelect • Servis modeli karar aracı")
    pencere.configure(bg=ACIK)
    pencere.option_add("*Font", "{Segoe UI} 11")
    baslik = tk.Frame(pencere, bg=LACIVERT, padx=24, pady=16)
    baslik.pack(fill="x")
    tk.Label(baslik, text="CloudSelect", font=("Segoe UI", 19, "bold"),
             bg=LACIVERT, fg="white").pack(side="left")
    ilerleme = tk.Label(baslik, bg=LACIVERT, fg="#B6EBE3")
    ilerleme.pack(side="right")

    sol = tk.Frame(pencere, bg="white", padx=20, pady=12)
    sol.pack(side="left", fill="both", expand=True, padx=(18, 9), pady=18)
    cevaplar = []
    for sira, soru in enumerate(SORULAR, start=1):
        cevap = tk.IntVar(value=-1)
        cevaplar.append(cevap)
        satir = tk.Frame(sol, bg="white", pady=8)
        satir.pack(fill="x")
        tk.Label(satir, text=f"{sira}. {soru}", bg="white", fg=LACIVERT,
                 wraplength=400, justify="left").pack(anchor="w")
        for metin, deger in [("Evet", 1), ("Hayır", 0)]:
            tk.Radiobutton(satir, text=metin, variable=cevap, value=deger,
                           command=guncelle, bg="white", fg=YESIL,
                           activebackground=ACIK).pack(side="left", padx=(0, 16))

    sag = tk.Frame(pencere, bg=LACIVERT, padx=22, pady=24)
    sag.pack(side="right", fill="both", padx=(9, 18), pady=18)
    tk.Label(sag, text="ÖNERİLEN MODEL", bg=LACIVERT, fg="#B6EBE3").pack(anchor="w")
    sonuc = tk.Label(sag, font=("Segoe UI", 32, "bold"), bg=LACIVERT, fg="white")
    sonuc.pack(anchor="w")
    gerekce = tk.Label(sag, width=27, wraplength=245, height=5, justify="left",
                       anchor="nw", bg=LACIVERT, fg="white")
    gerekce.pack(anchor="w")
    katman = tk.Label(sag, bg=LACIVERT, fg="#B6EBE3")
    katman.pack(anchor="w")
    tk.Button(sag, text="Yanıtları sıfırla", command=sifirla, bg="#B6EBE3",
              fg=LACIVERT, relief="flat", pady=7).pack(side="bottom", fill="x", pady=(18, 0))
    guncelle()
    pencere.mainloop()
