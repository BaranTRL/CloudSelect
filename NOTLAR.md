# CloudSelect geliştirme notları

## İlk çalıştırmada ne yanlış gitti?

Python ile Pandas’ı içe aktarmayı denediğimde `ModuleNotFoundError` hatası aldım. Proje klasöründe `.venv` adlı bir sanal ortam oluşturdum. İlk indirme denemesinde paket sunucusuna bağlanamadım. Ağ erişimi sağlandıktan sonra Pandas ve Matplotlib kurulumunu tamamladım. Programı sanal ortamdaki Python ile çalıştırınca analiz tablosu ve grafik oluştu.

## Hesaplamayı nasıl kontrol ettim?

IaaS satırındaki altı hücrenin üçünü elle “Müşteri” olarak saydım. Python da aynı satır için 3 sonucunu verdi. Sonra PaaS satırındaki ağ hücresini yalnızca bellekte “Sağlayıcı”dan “Müşteri”ye çevirdim. PaaS toplamı 2’den 3’e çıktı ve diğer dört toplam değişmedi. Deneme bittikten sonra kaynak CSV’yi tekrar okuduğumda PaaS değeri yine 2 idi.

## Öneri için katman sayısı neden yetmedi?

PaaS ve FaaS modellerinde müşterinin yönettiği katman sayısı 2 çıktı. Bu sayıya bakarak okul sitesi ile fotoğraf küçültme işini birbirinden ayıramadım. Bu yüzden karar fonksiyonunda işin yalnızca bir olayla tetiklenen kısa bir fonksiyon olup olmadığını sordum. İlk üç cevap hayırken son cevabı hayırdan evete çevirdiğimde öneri PaaS’tan FaaS’a geçti.

## Hatalı ve eksik cevapları nasıl sınadım?

Terminalde geçersiz bir cevap olarak `x` girdim. Program uyarı verip aynı soruyu tekrarladı ve boşluklarla yazılmış ` EVET ` cevabını kabul etti. Arayüzde cevapsız soruyu `-1`, hayır cevabını `0` ile tuttum. Böylece ilk açılışta dört hayır verilmiş gibi PaaS önerilmesini önledim. Dört sorunun 16 olası cevap dizisini denedim ve hepsinde ilk olumlu cevaba öncelik veren kuralın çalıştığını doğruladım. Bu test, her kurum için en iyi modelin seçildiğini kanıtlamaz.
