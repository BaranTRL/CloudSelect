# CloudSelect – Geliştirme Notları

## 1. Projeye nasıl başladım?

Projemin amacı, farklı ihtiyaçlara göre uygun bulut servis modelini öneren bir karar aracı geliştirmekti. İlk aşamada IaaS, PaaS, SaaS, FaaS ve DaaS modellerinin arasındaki farkları ele aldım. Bu modelleri karşılaştırabilmek için altı farklı sorumluluk katmanından oluşan bir CSV veri kümesi oluşturdum. Projenin geliştirilmesi sırasında ChatGPT Codex'ten destek aldım.

## 2. Kurulum sırasında hangi sorunlarla karşılaştım?

Projenin ilk çalıştırılmasında Pandas kütüphanesinin kurulu olmaması nedeniyle `ModuleNotFoundError` hatası oluştu. Bu sorunu çözmek için proje klasöründe bir sanal ortam oluşturuldu. İlk paket indirme denemesinde bağlantı sorunu yaşandı. Bağlantı sağlandıktan sonra Pandas ve Matplotlib kütüphaneleri kuruldu ve program başarıyla çalıştırıldı.

## 3. Hesaplamaların doğruluğunu nasıl kontrol ettim?

Python tarafından hesaplanan katman sayıları CSV dosyasındaki değerlerle karşılaştırıldı. Örneğin IaaS modelinde müşterinin üç katmandan sorumlu olduğu doğrulandı.

Ayrıca test amacıyla PaaS modelindeki ağ sorumluluğu geçici olarak değiştirildi. Katman sayısının 2'den 3'e yükseldiği ve diğer modellerin sonuçlarının değişmediği görüldü. Test sonrasında orijinal veri kümesi korundu.

## 4. Karar algoritmasında hangi sorun ortaya çıktı?

Başlangıçta müşterinin yönettiği katman sayısının servis modeli seçiminde yeterli olabileceği düşünüldü. Ancak PaaS ve FaaS modellerinin her ikisinde de müşterinin iki katmandan sorumlu olması nedeniyle yalnızca katman sayısına bakarak doğru seçim yapılamadığı görüldü.

Bu nedenle kullanıcıya dört farklı soru yönelten kural tabanlı bir karar algoritması oluşturuldu.

Örneğin bir web uygulamasının yayımlanması için PaaS önerilirken yalnızca bir fotoğraf yüklendiğinde çalışan kısa bir fonksiyon için FaaS önerilmektedir.

## 5. Hatalı kullanıcı girişleri nasıl düzeltildi?

Terminal uygulamasında kullanıcının geçersiz bir cevap vermesi durumunda sorunun yeniden sorulması sağlandı.

Görsel arayüzde ise henüz cevaplanmamış soruların otomatik olarak “Hayır” kabul edilmesi yanlış önerilere neden olabileceği için üç farklı değer kullanıldı.

| Değer | Anlamı |
|---|---|
| `-1` | Henüz cevaplanmadı |
| `0` | Hayır |
| `1` | Evet |

Böylece dört soru tamamlanmadan kullanıcıya öneri gösterilmesi engellendi. Dört sorunun oluşturduğu 16 farklı cevap kombinasyonu test edildi ve tüm sonuçların belirlenen karar kurallarıyla uyumlu olduğu doğrulandı.

## 6. Grafik ve görsel arayüz neden geliştirildi?

İlk grafik, servis modellerinin karşılaştırılmasını sağlıyordu. Ancak sonuçların daha kolay okunabilmesi için sütunların üzerine sayısal değerler eklendi ve grafik tasarımı güncellendi.

Görsel arayüzde kullanıcının önerilen modeli daha iyi anlayabilmesi için aşağıdaki bilgiler eklendi.

- Servis modelinin Türkçe ve İngilizce adı
- Önerinin gerekçesi
- Gerçek bir bulut hizmeti örneği
- Müşterinin ve sağlayıcının sorumlulukları
- Yönetilen katman sayısı
- Alternatif servis modeliyle karşılaştırma

Akış şeması da terminal uygulamasını, görsel arayüzü ve karar algoritmasını daha anlaşılır gösterecek şekilde yeniden düzenlendi.

## 7. Kullanım senaryoları nasıl geliştirildi?

İlk senaryo tablosunda önerilen model ve gerekçesi bulunuyordu. Ancak hangi kullanıcı cevaplarının bu sonuca ulaştırdığı yeterince açık değildi.

Bu nedenle beş farklı kullanım senaryosu ayrıntılandırıldı. Her senaryoya ihtiyaç açıklaması, dört kullanıcı cevabı, önerilen model, karar gerekçesi ve örnek hizmet bilgisi eklendi.

Sonuçların daha sonra incelenebilmesi için CSV dosyasına kaydedilmesi sağlandı.

## 8. Yapay zekâ desteğinden nasıl yararlandım?

Projenin araştırma, kod geliştirme, hata çözme, test, görsel tasarım ve dokümantasyon aşamalarında ChatGPT Codex'ten kapsamlı destek aldım.

Projenin kodlarının oluşturulmasında ve geliştirilmesinde yapay zekâdan yararlandım. Uygulamanın tasarımı, senaryoları ve geliştirilmesi gereken noktalar hakkında değerlendirmeler yaparak değişikliklere yön verdim.

Projenin çalışma mantığını öğrenmek için bulut servis modelleri, Python kodları ve karar algoritması üzerine çalışmaya başladım.

CloudSelect uygulamasının kendi karar mekanizması ise yapay zekâ kullanmaz. Kullanıcının cevaplarına göre önceden belirlenmiş kurallarla öneri üretir.

## 9. Projenin sınırlılıkları ve geliştirme fikirleri

CloudSelect eğitim amacıyla geliştirilmiş bir karar destek aracıdır. Gerçek bir kurumun ihtiyaç duyabileceği bütün teknik ve ekonomik koşulları değerlendirmez.

İlerleyen aşamalarda aşağıdaki özellikler eklenebilir.

- Maliyet ve bütçe karşılaştırması
- Güvenlik ve performans gereksinimleri
- Birden fazla servis modelinin birlikte önerilmesi
- Kullanıcı cevaplarına göre ağırlıklı puanlama
