# İlerleme, çevrimdışı ödül ve kalıcı rün akışı

## Kapsam ve kanıt düzeyi

Bu ek, mevcut `PROGRESSION.md` dosyasını değiştirmeden iki tekil kamu sayfasından alınan ek ayrıntıları kaydeder. İki sayfa da kendisini resmî olmayan fan vikisi olarak tanımlar. Aşağıdaki sayısal kurallar bu sitenin güncel veri iddialarıdır; oyun içinde bağımsız olarak sınanmış ya da geliştirici tarafından doğrulanmış sayılmaz.

## Kaynakta bildirilen ilerleme katmanları

### Kampanya ve bölüm seviyesi

Başlangıç rehberi üç perdeyi, her perdede dokuz olağan bölüm ve bir perde sonu boss'u olacak şekilde anlatır. Sayfanın verdiği zorluk aralıkları şöyledir:

| Zorluk | Bölüm seviyesi aralığı | Perde boss seviyeleri | Sonraki açılım |
|---|---:|---|---|
| Normal | 1–32 | 12, 22, 32 | Nightmare, seviye 33 Otlak |
| Nightmare | 33–52 | 40, 45, 52 | Hell, seviye 53 Otlak |
| Hell | 53–77 | 60, 69, 77 | Torment, seviye 78 Otlak |
| Torment | 78–95 | 85, 90, 95 | Daha yüksek zorluk yok; seviye 95 Kirlenmiş Komuta Odası açılır |

Sayfaya göre ilk boss'u yenmek ikinci perdeyi, ikinci boss'u yenmek üçüncü perdeyi açar. Üçüncü perde boss'u sonraki zorlukta Otlak'a geçişi sağlar. Perde boss'una girmek için zorlukla eşleşen Ruh Taşı gerektiği, bu taşların bölüm sandıklarından veya Küp Teklif tariflerinden elde edilebildiği de rehberde belirtilir.

Sayfa ayrıca Nightmare, Hell ve Torment zorluklarında 1-10'u temizlemenin aynı zorluk seviyesindeki Veba Diyarı'nı Portal arayüzünde açtığını bildirir. Bu, ana kampanya açılımından ayrı bir hedef olarak tutulmalıdır.

### Kahraman seviyesi ve takım

Başlangıç rehberinin altı sınıflı özetinde Şövalye, Korucu ve Büyücü temel oyunun başlangıç kahramanları olarak; Rahip ücretsiz DLC, Avcı ve Katil ücretli DLC kahramanları olarak sunulur. Rehber her sınıf için ayrıca 500 altın açma maliyeti yazar. Bu sınıf erişim ve maliyet bilgisi sayfa iddiasıdır; oyun hesabında veya ayrı bir resmî kayıtla doğrulanmadı.

Rehber, bölüm seviyesinin takımın ilerlemesi için ana referans olduğunu ve çevrimdışı kahraman deneyiminin her kahramanın kendi seviyesi ile etkin bölüm seviyesi arasındaki farka göre değiştiğini belirtir. Çevrimdışı deneyim takım üyeleri arasında bölünmez: düzenlenmiş her kahraman hesaplanan tam temel miktarı, kendi seviye cezası uygulandıktan sonra alır. Ayrı kahraman seviye başına deneyim eşiği tablosu bu iki yeni sayfada verilmemiştir.

Mevcut yerel mekanik notunda kahraman üst seviyesi 100 ve toplam deneyim 1.997.771.834 olarak kayıtlıdır (`en~mechanics/`). Bu iki değer bu ek için yeni sayfalardan yeniden doğrulanmadı; güncel oyunda değişmiş olabilecekleri ayrıca test edilmelidir.

### Kahraman seviyesi, rün ağacı ve Küp aynı ölçü değildir

Mevcut kaynak notları rün ağacını kahraman seviyesi 3'te, Küp sistemini kahraman seviyesi 4'te açılan hesap ilerleme sistemleri olarak verir. Yeni başlangıç rehberinde geçen Küp seviyesi 1, 5, 8 ve benzeri değerler ise Küp menüsü açıldıktan sonraki **Küp'ün kendi seviyesi** ile işlem açılımlarını anlatır. İki seviye türünü aynı eşik tablosunda karıştırmamak gerekir.

Bu kaynak katmanlarının işlevi farklıdır:

- **Kampanya seviyesi**, hangi bölüm ve zorlukların erişilebilir olduğunu, çevrimdışı ödül tablosunda hangi temel satırın seçileceğini belirler.
- **Kahraman seviyesi**, her kahramanın kendi deneyim ve seviye ilerlemesidir; çevrimdışı deneyimde bölüm seviyesiyle karşılaştırılır.
- **Rün ağacı**, hesap genelinde pasif bonus ve özellik açılımları sağlar. Düğümler altınla satın alınır.
- **Küp seviyesi**, eşya işleme deneyimiyle ilerler ve işlem türü/tarif erişimini belirler.

## Çevrimdışı ödül akışı

### Açılım, süre ve ödül türü

Çevrimdışı ödül, rün ağacındaki tek kademeli **Rune of Repose** ile 100 altına açılır. Rehberin verdiği etki, oyun kapalıyken altın ve deneyim kazanılmasıdır. Bu akışta eşya veya sandık düşmediği iki kaynakta da açıkça belirtilir.

Çevrimdışı süre hesaplanırken geçen süre en fazla 28.800 saniye, yani sekiz saat, sayılır. Arada 30 günden uzun zaman geçmişse veya çıkış zaman damgası geçersiz/0 ise ödül sıfır olur. Bu nedenle sekiz saatlik sınır, 30 günlük yokluk davranışıyla aynı kural değildir: sekiz saat ödül hesabının üst sınırı; 30 gün ise oturumun geçersiz sayılması için bildirilen ayrı sınırdır.

### Temel oran ve kahraman başına hesap

Ödül, oyuncunun etkin bölüm seviyesine uyan ilk oran satırından alınır. Sayfanın formül tarifi, satırdaki saatlik öldürme ve bölüm temizleme adetlerini çevrimdışı saatle ölçekler:

- **Altın:** öldürmelerin ve boss temizlemelerinin temel altın katkısı toplanır; ayrıca çevrimdışı altın yüzdesi eklenir. Kahraman seviyesi farkı altın hesabına ceza uygulamaz.
- **Deneyim:** öldürmelerin ve boss temizlemelerinin temel deneyim katkısı toplanır. Sonra her düzenlenmiş kahraman için bölüm-kahraman seviye cezası ve çevrimdışı deneyim yüzdesi uygulanır. Deneyim, takım üyelerine paylaştırılmaz.

Rehber bu formüllerin temel değerlerini sayfa içi bir tabloyla örnekler. Örneğin bölüm seviyesi 1 satırı saatte 180 öldürme, 20 temizleme, 1 temel altın ve 1 temel deneyim; seviye 75 satırı saatte 4.420 öldürme, 10 temizleme, 466 temel altın ve 9.054 temel deneyim bildirir. Bunlar oyuncunun gerçek saatteki gözlemi değil, rehberin taban tablo değerleridir.

Metin, genel altın ve deneyim hesap bonuslarının çevrimdışı akışta uygulanmadığını; bunun yerine özel çevrimdışı altın/deneyim yüzdelerinin kullanıldığını söyler. Gerçek oyunda hangi bonus etiketlerinin bu “genel bonus” kümesine girdiği sayfa metninde ayrıntılı sınıflandırılmamıştır.

## Kalıcı rün bonuslarının akışı

Çevrimdışı özellik üç adıma ayrılır:

1. **Özelliği aç:** Rune of Repose, 100 altın karşılığında çevrimdışı altın ve deneyim sistemini etkinleştirir.
2. **Ödül türünü büyüt:** ilk dalda Rune of Hoarding altın, Rune of Training deneyim miktarını artırır. İki düğüm de sayfada kademe başına +%10, en çok üç kademe olarak anlatılır; kademelerin maliyetleri sırasıyla 500, 1.000 ve 1.500 altındır.
3. **Daha derin bonusları seç:** sayfa ileride aynı adlarla başka Hoarding/Training düğümleri ve ayrıca beş kademeli +%10 altın/deneyim ile +%5 deneyim düğümleri bulunduğunu söyler. Aynı adların birden çok düğümde geçmesi nedeniyle bu ikinci grup, düğüm kimliği ve ön koşulu eşleştirilmeden tekil bonus hesabına katılmamalıdır.

Bu ayrım, “Rune of Repose açık” olmasının “en yüksek çevrimdışı kazanç” anlamına gelmediğini gösterir. Açılım düğümü özelliği etkinleştirir; bonus düğümleri daha sonra kazancı büyütür. Bonusların birbirine eklenme sırası ve çarpımsal/toplamsal birleşimi yeni çevrimdışı rehberinde açık bir genel kural olarak verilmemiştir.

## Kaynak bilgisinden çıkarım ve Noob Ways uygulaması

Bu bölümdeki öneriler kaynak iddiası değil, Noob Ways için tasarım çıkarımıdır.

- Kampanya, kahraman ve hesap gelişimini ayrı ekran kartları veya ilerleme şeritleriyle göstermek; bir rünün neden bir kahraman seviyesini yükseltmediğini anlaşılır kılar.
- Çevrimdışı ekranda süre sayacı, sekiz saatlik hesap tavanı, son etkin bölüm, her kahraman için seviye farkı katsayısı ve altın/deneyim bonuslarının kaynağı ayrı ayrı gösterilebilir.
- Bir kahraman etkin bölümden çok geride veya ilerideyse, tahmini çevrimdışı deneyim düşüşünü rünü almadan önce göstermek, yüksek bölümün her zaman daha iyi kahraman geliştireceği yanılgısını azaltabilir.
- Rune of Repose açılımı ve sonraki bonusların bedelleri tek satırda gizlenmemeli; açılım maliyeti, kademe bedeli, toplam birikimli bedel ve açılmamış ön koşul ayrı sunulmalıdır.
- Sekiz saatlik ödül tavanı, oyuncu geri döndüğünde dolu bir sayaç ve “fazladan bekleme yeni ödül biriktirmiyor” açıklamasıyla gösterilebilir. 30 günlük iptal sınırı için de uzun süreli geri dönüş senaryosunda ayrı durum metni gerekir.
- Kampanya seviyesi 95'te sonlanırken çevrimdışı tablo iddiasının 116'ya kadar sürmesi aşağıdaki kaynak uyuşmazlığı nedeniyle veri modelinde sessizce birleştirilmemelidir.

## Belirsizlikler ve uyuşmazlıklar

1. **İki yeni sayfa ikincil kaynaktır.** Her ikisi de fan vikisi sayfasıdır ve geliştirici tarafından yayımlanmış doğrulama olarak ele alınmamalıdır.
2. **Seviye aralığı farkı:** başlangıç rehberi Torment kampanya seviyesini 95'te bitirir; çevrimdışı ödül tablosu 1–116 seviyelerini kapsadığını yazar. 96–116 satırlarının hangi oyun moduna, bölüm türüne veya sürümüne ait olduğu bu iki sayfada açıklanmıyor.
3. **Kahraman deneyim eğrisi eksik:** ödül cezasının minimum 0,01'e düşebildiği yazsa da tam seviye-ceza fonksiyonu verilmez. Bu nedenle belirli bir kahramanın belirli bölümde alacağı deneyim miktarı yalnız bu metinle yeniden hesaplanamaz.
4. **Bonus kapsamı:** genel altın/deneyim bonuslarının uygulanmadığı iddiası var; hangi statların “genel” kabul edildiği ve rün bonuslarının kesin işlem sırası açıklanmıyor.
5. **Derin rün eşlemesi:** tekrarlanan Hoarding/Training adlarının tam düğüm kimlikleri, dalları ve bağımlılıkları bu rehberde verilmemiştir. Derin düğümlerle ilgili artışlar açıklama düzeyinde kalır.
6. **Kahraman erişim bedeli:** her sınıf için 500 altın ifadesi DLC gereksinimleriyle birlikte verilir; ücretsiz başlangıç kahramanlarının da satın alınması gerekip gerekmediği belirsizdir. Bu maliyet yeni oyuncu rotasında kesin harcama olarak kullanılmamalıdır.
7. **Geçerlilik:** sayfalar kendi güncelleme tarihini 2026-11-17 olarak bildirir. Oyun sürümüyle eşleşme ve bu tarihten sonraki değişiklikler yerel olarak kontrol edilmedi.

## Kaynak kimlikleri

- `en~guides/offline-rewards/` — “Task Bar Hero Offline Rewards: Gold, EXP, 8-Hour Cap & Runes”; tekil sayfa okuması.
- `en~guides/beginner-guide/` — “Task Bar Hero Beginner Guide: Classes, Stages, Gear, and Early Cube”; tekil sayfa okuması.
- `tr~runes/` — yerel notlarda bulunan rün ağacı açılımı ve genel kapsam bağlamı.
- `en~mechanics/` — yerel notlarda bulunan kahraman azami seviyesi bağlamı; bu ek sırasında yeniden okunmadı.
