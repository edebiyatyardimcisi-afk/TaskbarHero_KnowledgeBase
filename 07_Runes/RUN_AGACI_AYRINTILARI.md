# Rün ağacı ayrıntıları

## Açılma ve kapsam

Taskbar Hero topluluk vikisi rün ağacını kahraman seviye 3'te açılan hesap genelinde pasif bir sistem olarak tanımlar. Kaynak 197 düğüm ve 195 bağlantı bildirir. Tam sıfırlama mümkün olarak anlatılır. Sıfırlamanın altın bedeli, iade kapsamı ve herhangi bir sınırlaması bu incelemede doğrulanmadı. Kaynak kimliği tr~runes/ .

Sayfa ağacı dizilim, altın, deneyim, depolama, sandık, savaş, çevrimdışı ilerleme ve Küp alanlarına ayırır. Örneğin çevrimdışı ödül için açılma düğümü ile altın ve deneyim artışı ayrı işlevler olarak sunulur. Çevrimdışı süre üst sınırı 8 saat olarak belirtilir. Hesaplama yöntemi ve bonusların birlikte uygulanma sırası açıklığa kavuşmadı.

## Yuva maliyetleri

| Kaynakta belirtilen açılım | Altın | Kesinlik |
|---|---:|---|
| İkinci kahraman | 50.000 | Sayfada verilen değer |
| Üçüncü kahraman | 150.000 | Sayfada verilen değer |
| İkinci aktif yetenek yuvası | Yaklaşık 50.000 | Yaklaşık değer |

Bu fiyatlar açılım özetindendir. 21 ve 24 numaralı Komuta düğümlerinden hangisinin hangi maliyete karşılık geldiği doğrudan doğrulanmadı. Bu nedenle maliyetler veri dosyasında tekil düğüme bağlanmadı. Birden fazla açılımın koşullu toplamını hesaplarken önce hangi yuvaların zaten açık olduğunu kontrol etmek gerekir.

## Düğüm kimliği ve kademe

VERI.json seçili düğümleri sayfadaki kimlik, ad, azami kademe ve önceki/sonraki alanlarıyla saklar. Aynı ad birden fazla kimlikte bulunabilir. Örneğin 21 ve 24 Komuta adını taşır ve ikisi de azami 1 kademelidir. 10 Servet azami 3 kademelidir. 23 Genişleme azami 5 kademelidir. Kademe sayısı satın alma maliyetini veya tek kademenin etkisini tek başına göstermez.

Tabloda boş gösterilen komşuluk, ilgili sütunda bir değer bulunmadığı anlamına gelir. Bu durum düğümün oyun içinde koşulsuz açıldığını kanıtlamaz. Örneğin 20 için sonraki sütununda 21 bulunurken 21'in önceki sütununda 23, 24, 26 ve 27 görünür. Kaynağın sütunları tam karşılıklı bir grafik sunmuyor olabilir. Bu nedenle karşılıklı kenarlar otomatik eklenmedi.

## Karar alanları

| Alan | Kaynakta ilişkilendirilen fayda | Ölçüm önerisi |
|---|---|---|
| Dizilim | Kahraman ve aktif yetenek yuvaları | Takımın temizleme süresi, hayatta kalma |
| Altın | Öldürme, boss ve simya getirileri | Saatlik net altın, harcama sonrası bakiye |
| Deneyim | Öldürme başına deneyim | Saatlik deneyim, seviyeye ulaşma süresi |
| Depolama | Envanter, kasa ve otomatik sandık açma | Eşya yönetimine ayrılan süre |
| Sandık | Düşme oranı ve kapasite | Açılan sandık sayısı, taşma sıklığı |
| Savaş | Saldırı, zırh, hareket, saldırı hızı | Sabit bölümde temizleme süresi |
| Çevrimdışı | Ödül açılımı, altın ve deneyim artışı | Aynı çevrimdışı sürede net kazanım |
| Küp | Simya ve üretim katkıları | İşlem başına kaynak ve çıktı |

Tablonun ölçüm sütunu tasarım değerlendirmesidir. Kaynakta verilen bonusun diğer bonuslarla toplamsal mı çarpımsal mı birleştiği her alan için doğrulanmadı.

## Noob Ways için değerlendirme

Yuva açılımı takım seçimini genişletir. Sayısal bir savaş artışının etkisi ise mevcut takımın darboğazına bağlıdır. Deney için aynı başlangıç kaydından iki kopya oluşturup birinde yuva, diğerinde savaş artışı alınabilir. Aynı bölümde başarısızlık sayısını, temizleme süresini ve harcanan toplam altını kaydedin. Bu deney önerisi TBH'nin dahili hesaplama kuralı hakkında bir iddia değildir.

Arayüzde düğüm kimliği, mevcut ve sonraki kademe, bedel, açıkça tanımlanmış ön koşullar ve sıfırlama önizlemesi gösterilebilir. Çoklu ön koşulların tümünün mü yoksa herhangi birinin mi gerektiği tasarımda ayrı belirtilmelidir. Kaynaktaki önceki ve sonraki sütunlarından bu kural doğrulanmadı.
