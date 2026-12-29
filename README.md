# CloudSelect

Bir kurum kendi uygulamasını mı geliştirecek, hazır yazılım mı kullanacak, yoksa çalışanlarına uzaktan masaüstü mü sağlayacak? Bu proje, bu ihtiyaçları ve kurumun üstlenmek istediği yönetim görevlerini karşılaştırarak bir bulut servis modeli önermeyi amaçlar.

## Windows’ta çalıştırma

Python 3.14 ve Tkinter bulunan bir bilgisayarda proje klasöründe PowerShell açın. İlk kurulum için aşağıdaki iki komutu çalıştırın.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

1. Analiz ve beş örnek için `.\.venv\Scripts\python.exe main.py` çalıştırın. İlk soruya `h` verirseniz dosyalar oluşturulduktan sonra program kapanır.
2. Pencereli sürüm için `.\.venv\Scripts\python.exe arayuz.py` çalıştırın. Dört seçimi de işaretleyin. Sonuç her değişiklikte yenilenir. Bu sürüm dosya yazmaz.

## Program akışı

Sol ve orta sütun iki ayrı başlangıç yolunu gösterir. Her iki sürüm de sağdaki karar fonksiyonunu çağırır. [Geliştirme notlarında](NOTLAR.md) kurulum sorununu ve testleri anlattım.

![Terminal, pencere ve ortak karar fonksiyonu](docs/akis_semasi.png)

## Sonuçlar

[Katman analizinde](outputs/katman_analizi.csv) IaaS ve DaaS 3, PaaS ve FaaS 2, SaaS 1 katmanla eşleşti. [Grafik](outputs/servis_karsilastirma.png) ve [beş senaryo](outputs/senaryo_sonuclari.csv) aynı klasördedir.

![Müşterinin yönettiği katman sayısı — IaaS 3, PaaS 2, SaaS 1, FaaS 2, DaaS 3](outputs/servis_karsilastirma.png)

Karar önceliği masaüstü (DaaS), hazır uygulama (SaaS), işletim sistemi kontrolü (IaaS) ve olayla çalışan kısa fonksiyon (FaaS) şeklindedir. İlk olumlu yanıt belirleyicidir. Dört olumsuz yanıtta yönetilen bir platformda uygulama yayınlanacağı varsayılır (PaaS).

## Sorumluluk matrisi

[data/servis_modelleri.csv](data/servis_modelleri.csv) resmî belgelerden yararlanarak hazırladığımız örnek bir veri kümesidir. Dosya virgülle ayrılmıştır ve UTF-8 BOM kodlaması kullanır. Her satır bir modeli, her katman hücresi seçilen görevi esas olarak kimin üstlendiğini gösterir.

| Katman | Karşılaştırdığımız görev |
| --- | --- |
| Uygulama | İş uygulamasını geliştirmek veya masaüstünde kurup güncellemek |
| Veri | Kurumun verisinin içeriğine ve erişim izinlerine karar vermek |
| İşletim Sistemi | Konuk işletim sisteminin ayar ve güncellemelerini yönetmek |
| Sunucu | Fiziksel sunucu donanımını işletmek |
| Depolama | Fiziksel depolama donanımını işletmek |
| Ağ | Fiziksel ağ altyapısını işletmek |

## Satırlar nasıl okunur?

- **IaaS (Infrastructure as a Service)** — Kurum sanal makineye uygulamasını kurar ve işletim sistemini günceller. Fiziksel sunucuyu sağlayıcı işletir.
- **PaaS (Platform as a Service)** — Kurum web uygulamasının kodunu yayınlar. Platform işletim sistemini yönetir.
- **SaaS (Software as a Service)** — Kurum hazır muhasebe yazılımını kullanır ve kayıtlarına kimlerin erişeceğini belirler. Yazılımı sağlayıcı günceller.
- **FaaS (Function as a Service)** — Kurum bir fotoğraf yüklendiğinde çalışacak fonksiyonu yazar. AWS Lambda örneğinde sunucu ve işletim sistemi bakımı sağlayıcıya aittir.
- **DaaS (Desktop as a Service)** — Windows 365 örneğinde kurum bulut masaüstündeki uygulamaları ve işletim sistemi güncellemelerini yönetir. Microsoft hizmet altyapısını işletir.

## Sınırlılıklar

1. İki etiket ortak sorumlulukların tamamını göstermez. Örneğin SaaS müşterisi uygulamanın erişim ayarlarını yine yönetebilir.
2. Fiziksel ağ ve depolama sayılır. Sanal güvenlik duvarı, disk boyutu ve yedekleme tercihleri ayrı katmanlar olarak sayılmaz.
3. Katman sayısı iş yükünü veya maliyeti ölçmez. PaaS ile FaaS aynı sayıya ulaşabilir. Öneri için uygulamanın nasıl çalışması gerektiği de sorulmalıdır.
4. DaaS satırı kurumun yönettiği Windows 365 masaüstünü temsil eder. Farklı hizmet sözleşmelerinde görevler değişebilir.

## Bonus · Genel, özel ve hibrit bulut

Servis modeli hangi işleri müşterinin üstlendiğini açıklar. Dağıtım modeli ise altyapıyı kimlerin kullanabildiğini ve ortamların nasıl bağlandığını anlatır. Örneğin bir okulun uygulama platformu (PaaS) genel bulutta sunulabilir.

| Dağıtım modeli | Ayırt edici özellik | Örnek |
| --- | --- | --- |
| Genel bulut (Public Cloud) | Sağlayıcı hizmeti genel kullanıma sunar. Müşteri verileri erişim izinleriyle korunabilir. | Bir okul, tanıtım sitesini isteyen herkesin satın alabildiği bir bulut platformunda yayınlar. |
| Özel bulut (Private Cloud) | Altyapı yalnızca bir kuruluşa ayrılır. İşletmeyi dışarıdan bir sağlayıcı üstlenebilir. | Bir üniversite, yalnızca kendi fakültelerine sanal makine sağlayan bir bulut kurar. |
| Hibrit bulut (Hybrid Cloud) | Ayrı bulutlar veri veya uygulama taşımaya izin veren bir teknolojiyle bağlanır. | Üniversite, özel bulutun kapasitesi dolunca simülasyon işlerini bağlı genel buluta aktarır ve sonuçları geri alır. |

Örnekler eğitim amacıyla oluşturuldu. Bir web sitesinin herkese açık olması tek başına genel bulut kullandığını göstermez. Birbirinden kopuk iki bulut kullanmak da tek başına hibrit yapı oluşturmaz.

## Resmî kaynaklar

Tüm bağlantılara 20 Aralık 2026 tarihinde erişildi.

- [NIST SP 800-145 — The NIST Definition of Cloud Computing, s. 3](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf#page=7) — Dağıtım modellerinin tanımları.

- [Microsoft Learn — Bulutta paylaşılan sorumluluk](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility/) — IaaS, PaaS, SaaS ve fiziksel altyapı ayrımı.
- [AWS — Lambda](https://docs.aws.amazon.com/cli/latest/reference/lambda/) — Fonksiyon kodu, sunucu ve işletim sistemi bakımı.
- [Microsoft Learn — Windows 365 Enterprise](https://learn.microsoft.com/en-us/windows-365/enterprise/overview) — Bulut masaüstü örneği.
- [Microsoft Learn — Windows 365 sorumlulukları](https://learn.microsoft.com/en-us/windows-365/customer-microsoft-responsibilities) — Müşterinin işletim sistemi ve uygulama yönetimi.
