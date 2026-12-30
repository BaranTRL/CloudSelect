# CloudSelect · Bulut servis modeli karar aracı

Bir üniversite kulübü etkinlik kayıtlarını kendi web uygulamasında toplamak istiyor. Bir mağaza ise yüklenen ürün fotoğraflarını otomatik olarak küçültmek istiyor. İki ekip de sunucu bakımıyla uğraşmak istemiyor. **İkisine de aynı bulut hizmeti mi uygun?**

CloudSelect, dört evet/hayır sorusuyla beş servis modelinden birini önerir ve nedenini açıklar. Python ile geliştirdiğim araçta öneriyi sabit karar kuralları belirler. Ayrıca altı teknik görevin kaçını müşterinin üstlendiğini CSV verisinden hesapladım.

## Tek yanıt değişince öneri nasıl değişir?

İki ekip de ilk üç soruya **Hayır** diyor. Uzaktan masaüstüne, hazır yazılıma veya sanal sunucunun işletim sistemini yönetmeye ihtiyaçları yok.

**Yalnızca bir olayla tetiklenen kısa bir fonksiyon mu çalışacak?**

| İhtiyaç | Son yanıt | Öneri | Müşterinin görevleri |
| --- | --- | --- | --- |
| Kulübün kayıt uygulamasını yayımlamak | Hayır | **PaaS** | Uygulama ve veri (2/6) |
| Fotoğraf yüklenince boyutunu küçültmek | Evet | **FaaS** | Uygulama ve veri (2/6) |

İki örnekte de müşteri aynı iki görevi üstlenir. Öneriyi değiştiren, ikinci örnekte yalnızca fotoğraf yüklendiğinde çalışan kısa bir işlem gerekmesidir.

## Windows’ta çalıştırma

Python 3.14 ve Tkinter bulunan bir bilgisayarda proje klasöründe PowerShell açın. İlk kurulum için aşağıdaki iki komutu çalıştırın.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

1. Analiz ve beş örnek için `.\.venv\Scripts\python.exe main.py` çalıştırın. İlk soruya `h` verirseniz dosyalar oluşturulduktan sonra program kapanır.
2. Pencereli sürüm için `.\.venv\Scripts\python.exe arayuz.py` çalıştırın. Dört seçimi de işaretleyin. Sonuç her değişiklikte yenilenir. Bu sürüm dosya yazmaz.

Terminalde kendi ihtiyacınız için öneri almak isterseniz ilk soruya `e` yazın. Arayüzde yukarıdaki örneği denemek için dört kez **Hayır** seçin. Sonra yalnızca son yanıtı **Evet** yapın. Model değişirken renkli göstergede iki bölüm dolu kalır. **Sıfırla** ile yeniden başlayabilirsiniz.

## Karar nasıl verilir?

[Terminal](main.py) ve [arayüz](arayuz.py) aynı `model_oner` fonksiyonunu kullanır. Program yanıtları aşağıdaki sırayla kontrol eder ve ilk **Evet** yanıtında durur.

1. Uzaktan masaüstü gerekiyor mu? → **DaaS**
2. Hazır uygulama yeterli mi? → **SaaS**
3. Sanal sunucunun işletim sistemini müşteri mi yönetecek? → **IaaS**
4. Yalnızca bir olayla tetiklenen kısa bir fonksiyon mu çalışacak? → **FaaS**

Dört yanıt da **Hayır** ise program, müşterinin kendi uygulamasını yönetilen bir platformda yayımlayacağını varsayar ve **PaaS** önerir.

Şemada solda terminalin dosya üretimini, ortada arayüzün yanıtları nasıl takip ettiğini, sağda iki sürümün kullandığı karar sırasını görebilirsiniz.

![Terminal ve arayüz akışı ile DaaS, SaaS, IaaS, FaaS ve PaaS karar yolları](docs/akis_semasi.png)

[NOTLAR.md](NOTLAR.md) dosyasında kurulum sorunlarını, çözümlerimi ve 16 yanıt kombinasyonunu nasıl sınadığımı anlattım.

## Analiz sonuçları

[Katman analizinde](outputs/katman_analizi.csv) her model için “Müşteri” yazan hücreleri saydım. IaaS ve DaaS için 3, PaaS ve FaaS için 2, SaaS için 1 görev çıktı. Bu sayılar görevlerin ne kadar zaman aldığını göstermez.

![Müşterinin yönettiği katman sayısı — IaaS 3, PaaS 2, SaaS 1, FaaS 2, DaaS 3](outputs/servis_karsilastirma.png)

## Beş kullanım senaryosu

Bunlar gerçekçi, kurgusal örneklerdir. Hizmet adları her model için birer örnektir. Program ürünler arasında fiyat veya performans karşılaştırması yapmaz.

| Senaryo | İhtiyaç | Öneri | Hizmet örneği | Müşterinin yönettiği katman |
|---|---|---|---|---|
| Mimarlık ofisi | Farklı şehirlerdeki mimarlar aynı iş masaüstüne bağlanacak. | DaaS | Windows 365 | 3/6 |
| Butik mağaza | Mağaza yazılım geliştirmeden fatura, gelir ve gider takibi yapacak. | SaaS | Paraşüt | 1/6 |
| Çok oyunculu oyun | Ekip özel sunucu yazılımını kurup işletim sistemi ayarlarını değiştirecek. | IaaS | Amazon EC2 | 3/6 |
| E-ticaret sitesi | Yeni ürün fotoğrafı yüklendiğinde kısa bir fonksiyon resmi küçültecek. | FaaS | AWS Lambda | 2/6 |
| Üniversite kulüpleri | Ekip kendi etkinlik ve kayıt uygulamasını işletim sistemi bakımı yapmadan yayımlayacak. | PaaS | Azure App Service | 2/6 |

[Sonuç tablosunda](outputs/senaryo_sonuclari.csv) her ihtiyacın dört cevabı, kararın gerekçesi ve hizmet örneği yer alır. “İşletim sistemi yönetimi” sütunu müşterinin sanal sunucuyu yönetmek isteyip istemediğini sorar. “Olay” yalnızca kısa bir işlem gerektiğinde Evet olur. E-ticaret örneğinde yalnız fotoğraf küçültme işlemini değerlendirdim.

## Veri kaynağı ve sorumluluk matrisi

[data/servis_modelleri.csv](data/servis_modelleri.csv) resmî belgelerden yararlanarak hazırladığım örnek bir veri kümesidir. Dosya virgülle ayrılmıştır ve UTF-8 BOM kodlaması kullanır. Her satır bir modeli, her katman hücresi seçilen görevi esas olarak kimin üstlendiğini gösterir.

| Katman | Karşılaştırdığım görev |
| --- | --- |
| Uygulama | İş uygulamasını geliştirmek veya masaüstünde kurup güncellemek |
| Veri | Kurumun verisinin içeriğine ve erişim izinlerine karar vermek |
| İşletim Sistemi | Konuk işletim sisteminin ayar ve güncellemelerini yönetmek |
| Sunucu | Fiziksel sunucu donanımını işletmek |
| Depolama | Fiziksel depolama donanımını işletmek |
| Ağ | Fiziksel ağ altyapısını işletmek |

### Matris satırları nasıl okunur?

- **IaaS (Infrastructure as a Service)** — Kurum sanal makineye uygulamasını kurar ve işletim sistemini günceller. Fiziksel sunucuyu sağlayıcı işletir.
- **PaaS (Platform as a Service)** — Kurum web uygulamasının kodunu yayımlar. Platform işletim sistemini yönetir.
- **SaaS (Software as a Service)** — Kurum hazır muhasebe yazılımını kullanır ve kayıtlarına kimlerin erişeceğini belirler. Yazılımı sağlayıcı günceller.
- **FaaS (Function as a Service)** — Kurum bir fotoğraf yüklendiğinde çalışacak fonksiyonu yazar. AWS Lambda örneğinde sunucu ve işletim sistemi bakımı sağlayıcıya aittir.
- **DaaS (Desktop as a Service)** — Windows 365 örneğinde kurum bulut masaüstündeki uygulamaları ve işletim sistemi güncellemelerini yönetir. Microsoft hizmet altyapısını işletir.

## Sınırlılıklar

1. İki etiket ortak sorumlulukların tamamını göstermez. Örneğin SaaS müşterisi uygulamanın erişim ayarlarını yine yönetebilir.
2. Fiziksel ağ ve depolama sayılır. Sanal güvenlik duvarı, disk boyutu ve yedekleme tercihleri ayrı katmanlar olarak sayılmaz.
3. Katman sayısı iş yükünü veya maliyeti ölçmez. PaaS ile FaaS aynı sayıya ulaşabilir. Öneri için uygulamanın nasıl çalışması gerektiği de sorulmalıdır.
4. DaaS satırı kurumun yönettiği Windows 365 masaüstünü temsil eder. Farklı hizmet sözleşmelerinde görevler değişebilir.
5. Birden fazla yanıt Evet ise yalnızca ilk eşleşme belirleyicidir. Örneğin hem masaüstü hem hazır yazılım isteyen bir kullanıcıya araç DaaS önerir.

## Bonus · Genel, özel ve hibrit bulut nasıl ayrılır?

Servis modeli, teknik işleri kimin üstlendiğini anlatır. Dağıtım modeli ise bulut altyapısının kimlere ayrıldığını ve farklı bulutların nasıl birlikte çalıştığını gösterir.

### Genel bulut (Public Cloud)

Bir okul, tanıtım sitesini herkesin hizmet satın alabildiği bir bulut platformunda yayımlar. **“Genel” sözcüğü platformu anlatır.** Okul, yönetim paneline erişimi yalnızca çalışanlarına verebilir.

### Özel bulut (Private Cloud)

Bir üniversite, fakültelerine dersler için sanal makineler sağlar. **Bulut altyapısının tamamı bu üniversiteye ayrılmıştır.** Sistemin bakımını dışarıdan bir şirket üstlense de bulut özel kalır.

### Hibrit bulut (Hybrid Cloud)

Üniversitenin özel bulutu yoğunlaştığında bekleyen simülasyonlar bağlı genel buluta aktarılır. Sonuçlar özel buluta döner. **İki ayrı bulutu hibrit yapan, aralarında iş ve veri aktarımı sağlayan bağlantıdır.**

![Özel bulut kapasitesi dolunca bekleyen simülasyonlar genel buluta gider ve sonuçlar özel buluta döner.](docs/hibrit_bulut.png)

Bu üç örnek eğitim amacıyla kurgulanmıştır. Tanımlar için aşağıdaki NIST SP 800-145 kaynağının 3. sayfasına bakabilirsiniz.

## Resmî kaynaklar

Aşağıdaki beş kaynağa 20 Aralık 2026 tarihinde erişildi.

- [NIST SP 800-145 — The NIST Definition of Cloud Computing, s. 3](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf#page=7) — Dağıtım modellerinin tanımları.

- [Microsoft Learn — Bulutta paylaşılan sorumluluk](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility/) — IaaS, PaaS, SaaS ve fiziksel altyapı ayrımı.
- [AWS — Lambda](https://docs.aws.amazon.com/cli/latest/reference/lambda/) — Fonksiyon kodu, sunucu ve işletim sistemi bakımı.
- [Microsoft Learn — Windows 365 Enterprise](https://learn.microsoft.com/en-us/windows-365/enterprise/overview) — Bulut masaüstü örneği.
- [Microsoft Learn — Windows 365 sorumlulukları](https://learn.microsoft.com/en-us/windows-365/customer-microsoft-responsibilities) — Müşterinin işletim sistemi ve uygulama yönetimi.

Arayüzdeki diğer ürün örnekleri için 30 Aralık 2026 tarihinde başvurulan kaynaklar

- [Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html) — IaaS
- [Azure App Service](https://learn.microsoft.com/en-us/azure/app-service/overview) — PaaS
- [Paraşüt](https://www.parasut.com/) — SaaS
