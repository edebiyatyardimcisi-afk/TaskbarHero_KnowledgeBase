# HTML arşivinde arayüz etkileşimleri

Bu envanter kullanıcı tarafından sağlanan 790 Türkçe HTML anlık görüntüsünün kaynak yapısından çıkarıldı. Sayaçlar aynı sayfanın sorgu ve hash kopyalarını da içerir. Bu sayımlar oyun içi arayüzün envanteri değildir.

## Ortak kontroller

- 790 anlık görüntüde birer `details` ve `summary` bulunur. Örnek sayfada bunlar dil menüsünü açıp kapatır.
- Arşiv genelinde 1.141 `input`, 1.210 `select` ve 348 `button` etiketi sayıldı. Aynı sayfanın kopyaları bu toplamlara dahildir.
- Tarama içinde `dialog` etiketi veya `role=tab` kontrolü bulunmadı. Sekme benzeri özel oyun menülerinin varlığı bu arşivden çıkarılamaz.

## Veri tablosu filtreleri

| Kaynak işareti | Arşiv toplamı |
|---|---:|
| `data-table-filter` panosu | 347 |
| En az bir filtre panosu bulunan HTML dosyası | 176 |
| Arama alanı | 347 |
| Filtre seçim alanı (`data-filter-key`) | 859 |
| Sıralama alanı | 347 |
| Sıfırlama düğmesi | 347 |
| Sonuç sayacı | 347 |

Kayıtlar sayfa yüklenirken tablo gövdesinden alınır. Arama boşlukları kırpar ve büyük/küçük harfi önemsemez. Arama yazımından 120 ms sonra uygulanır; `?q=` sorgu parametresi başlangıç aramasını doldurabilir. Arama satırın `data-search` değeri veya görünür hücre metni içinde eşleşir.

Birden fazla `data-filter-key` seçimi aynı satırda birlikte sağlanmalıdır. Seçim, satırdaki karşılık gelen `data-*` değerine eşitlik üzerinden uygulanır. Sıralama metin veya sayı alanını artan ya da azalan yönde dizer. Sıfırlama aramayı ve seçimleri temizler, özgün sırayı geri getirir ve bütün satırları gösterir. Filtre kodunda sayfalama adımı yoktur; filtre paneline bağlanan tablo satırları HTML içinde önceden bulunur.

Arşivde Drop Bulucu için 168 anlık görüntü vardır. Bu kopyaların tablo kümeleri aynı olduğundan veri tablolarında tekilleştirilmiştir. Filtre panolarının arşiv sayacı tekrar eden anlık görüntüleri ayrı ayrı sayar.

## Farm planlayıcısı

`tr~tools/farming/` sayfasında ortak tablo filtresinden ayrı bir hesaplayıcı bulunur. Girdiler değiştiğinde her aşama için temizleme süresi, saatlik XP, altın ve öldürme sayısı yeniden hesaplanır. Sabit süre modelinde her aşama aynı saniyeyi kullanır. HP modeli, seçilmiş referans aşamasının HP değerine göre süreyi orantılar. XP ve altın bonusları ilgili saatlik toplamı çarpar. Mod seçimi sıralama puanını XP, altın veya öldürme sayısı yapar. Sonuçlar azalan puanla, eşitlikte yüksek seviyeli aşama önce gelecek şekilde sıralanır. Azami seviye ve zorluk seçimleri görünürlüğü süzer.

Sayfa ayarları yalnız bu araç için `localStorage` anahtarı `tbh:farming-planner:v2` altında tutulur. Sıfırlama değerleri: 30 saniye, sabit süre, 1101 referans aşaması, yüzde 0 XP ve altın bonusu, 95 azami seviye, tüm zorluklar ve XP sıralaması. Bu hesaplayıcının varsayımları wiki aracının modelidir; gerçek oyun ödül hızının doğrulanması değildir.

## Seçilmiş tarayıcı gözlemleri

- İzole Chrome ve yerel DevTools ile Drop Bulucu, başarımlar, eşyalar, canavarlar, evcil hayvanlar, rünler, arama, yetenekler ve bölümler sayfalarındaki 13 tablo panosu çalıştırıldı. Drop Bulucu iki tablosu dahil 10 tekil sayfada toplam 950 filtre birleşimi ve 39 sıralama seçeneği geçti.
- Her tabloda eşleşen arama, eşleşmeyen arama ve sıfırlama sonrası görünürlük ile özgün satır sırası doğrulandı. Toplam 13 eşleşen arama, 13 eşleşmeyen arama ve 13 sıfırlama kontrolü geçti.
- Drop Bulucu'nun 194 satırlı eşya tablosunda 440, 120 satırlı aşama tablosında 20 filtre birleşimi çalıştırıldı.
- Farm planlayıcısında gömülü JavaScript formülleri ve 120 satırlı tablo gerçek Chrome'da çalıştırıldı. Sabit süre ve XP/altın bonusları, tüm satırlarda HP oranlı süre, 50 azami seviye filtresi (56 görünür), NORMAL zorluk filtresi (30 görünür), altın modunda azalan sıralama ve sıfırlama varsayılanları geçti. İzole profilin `localStorage` alanına sıfırlanmış ayarlar yazıldı.
- Aynı sayfada dil disclosure menüsü ile hamburger menü açılıp kapatıldı; ikisi de başlangıçtaki kapalı durumuna döndü.

Bu çalışma zamanı gözlemleri seçilmiş sayfalara aittir. 790 sayfanın veya 176 filtre içeren HTML dosyasının her durumu ayrı ayrı çalıştırılmadı. Sayfa ve tablo başına ham ölçümler `ETKILESIM_RUNTIME_KANITI.json` içindedir. CUA tarayıcı sağlayıcısı kullanılamadı; ayrı geçici Chrome profili ve loopback DevTools bağlantısı kullanıldı. Tarayıcı kanıtı yalnız yerel arşiv kopyalarını kapsar.

## Oyun arayüzü için sınır

Buradaki HTML, wiki araştırma araçlarını ve site gezinmesini gösterir. Noob Ways veya Taskbar Hero istemcisindeki HUD, ekipman ekranı, savaş menüsü ya da mağazanın gerçek etkileşimlerini kanıtlamaz. Oyun arayüzüne ait kaynakta bildirilen gözlemler ve bilinmeyenler bu klasördeki diğer kanıt dosyalarında ayrı tutulur.
