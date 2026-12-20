# CloudSelect

Bir kurum kendi uygulamasını mı geliştirecek, hazır yazılım mı kullanacak, yoksa çalışanlarına uzaktan masaüstü mü sağlayacak? Bu proje, bu ihtiyaçları ve kurumun üstlenmek istediği yönetim görevlerini karşılaştırarak bir bulut servis modeli önermeyi amaçlar.

## İlk aşama · Sorumluluk matrisi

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

## Resmî kaynaklar

Tüm bağlantılara 20 Aralık 2026 tarihinde erişildi.

- [Microsoft Learn — Bulutta paylaşılan sorumluluk](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility/) — IaaS, PaaS, SaaS ve fiziksel altyapı ayrımı.
- [AWS — Lambda](https://docs.aws.amazon.com/cli/latest/reference/lambda/) — Fonksiyon kodu, sunucu ve işletim sistemi bakımı.
- [Microsoft Learn — Windows 365 Enterprise](https://learn.microsoft.com/en-us/windows-365/enterprise/overview) — Bulut masaüstü örneği.
- [Microsoft Learn — Windows 365 sorumlulukları](https://learn.microsoft.com/en-us/windows-365/customer-microsoft-responsibilities) — Müşterinin işletim sistemi ve uygulama yönetimi.
