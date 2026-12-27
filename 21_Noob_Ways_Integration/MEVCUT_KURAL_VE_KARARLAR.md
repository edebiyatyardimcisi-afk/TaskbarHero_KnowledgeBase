# Noob Ways mevcut kuralları ve karar noktaları

## İncelenen yerel kapsam

GDD ve src/game/data.js, src/game/rules.js, src/game/combat.js salt okunur incelendi. Oyun çalıştırılmadı. Aşağıdaki mevcut davranışlar kod okumalarına dayanır.

| Alan | Mevcut uygulama | Tasarım açısından soru |
|---|---|---|
| Takım | Başlangıçta Savaşçı ve bir yuva açık. İkinci yuva 120, üçüncü yuva 650 altınlık rünle açılır. Üçüncü yuva ikinciyi gerektirir. | İlk açılımda uygun açık kahraman yoksa boş yuvanın amacı nasıl anlatılacak? |
| Ekipman | Silah, zırh, kalıntı yuvaları var. Otomatik kuşanma aktif takım üzerinde rol ağırlıklarıyla seçim yapar. Başka kahramanda takılı adaylar atlanır. | Sırayla yapılan seçim takımın toplam katkısı için en iyi dağılımı garanti etmez. |
| Sentez | Aynı nadirlikteki kuşanılmamış ilk üç eşya tüketilir ve bir üst nadirlikte eşya oluşturulur. | Oyuncu tüketilecek üç kimliği işlemden önce görebiliyor mu? |
| Satış | Tekli satış kuşanılmış eşyayı reddeder. Toplu satış boşta sıradan ve nadir olmayan eşyaları işler. Otomatik satış düşen eşyanın seçili nadirliğine göre uygulanabilir. | Saklanacak eşyanın korunması tüm satış yollarında tutarlı mı? |
| İlerleme | Aktif kahramanlar zaferde deneyim alır. Seviye atlama deneyim eşiğiyle otomatik veya altınla elle gerçekleşebilir. Yıldız yükseltme kahramanın kendi parçasını harcar. | Otomatik seviye ve elle yükseltmenin kaynak tüketimi açık mı? |
| Prestij | Yeterli ilerlemede taç eklenir, bölüm ilerlemesi başa döner, kahraman canları yenilenir. İncelenen işlev diğer durum alanlarını korur. | Oyuncu sıfırlanacak ve korunacak alanları önceden ayırt edebiliyor mu? |

GDD sentezi prototip için üçten bire olarak açıklar. Uygulamadaki SYNTHESIS_COUNT değeri 3'tür. Taskbar Hero Küp anlatımında dokuz girdili sentez bulunur. Bu iki oyunun maliyet ve başarı kuralları birbirine taşınmamalıdır. Kaynak kimliği tr~cube/ .

## Otomatik kuşanmanın sınırı

scoreItemForHero nadirlik sırası ile role özgü istatistik ağırlıklarını birleştirir. autoEquipBest takım sırasıyla her yuvayı tarar ve daha yüksek puanlı uygun adayı seçer. Bir aday başka kahramanda takılıysa onu otomatik seçim için atlar. Sonuç, tek kahramanın puanına göre iyileşirken takım düzeyindeki bütün olası dağılımların tarandığını göstermez.

Önerilen ilk adım, eski ve yeni eşya puanını ve en çok katkı sağlayan istatistikleri göstermek. Bu öneri mevcut arayüzde uygulanmış olarak doğrulanmadı. Bir eşyayı iki kahraman da istiyorsa kararın sırası sonuç üzerinde etkili olabilir. Takım çapında farklı bir algoritma ancak bu durumun ölçüldüğü ve anlamlı kayıp doğurduğu gösterilirse değerlendirilmeli.

## Prestij katkısı

getPrestigeMultiplier saldırı ve altın hesabında 1 + 0,25 × taç biçimini kullanır. İncelenen getHeroStats içinde azami cana aynı prestij çarpanı uygulanmaz. Bu ayrım oyuncuya gösterilecek özetin hesabıyla uyumlu tutulmalıdır.

## Öncelikli kararlar

1. Sentez önizlemesi tüketilecek kimlikleri ve hedef nadirliği göstermeli.
2. Eşya koruması eklenirse tekli satış, toplu satış ve sentez aynı koruma kuralını uygulamalı.
3. Prestij önizlemesi bölüm ilerlemesini, kazanılacak tacı ve korunan kaynakları göstermeli.
4. Otomatik kuşanma karar açıklaması ilk aşamada mevcut puanı kullanmalı.

Bu maddeler öneridir. Oyun kodu ve GDD değiştirilmedi. Kararların kabul ölçütleri ayrı denetim kaydında yer alır.
