# Büyücü ayrıntılı değerlendirmesi

## Kaynakta bildirilen başlangıç durumu

Rol Elementsel alan hasarı. Ekipman Asa ve küre. Erişim Ücretsiz başlangıç. Aşağıdaki değerler ekipmansız seviye 1 içindir.

| Ölçüt | Değer |
|---|---:|
| DPS | 1.14 |
| Saldırı | 2 |
| Saldırı hızı | 0.55 |
| Kritik şansı | %5 |
| Kritik hasar | %165 |
| Can | 50 |
| Zırh | 5 |
| Hareket | 770 |

## Seçili aktif yetenekler

| Yetenek | Yetenek kimliği | Ağaç düğümü | Açılma değeri | Azami kademe |
|---|---:|---:|---:|---:|
| Ateş Topu | 30101 | 301003 | 0 | 5 |
| Şimşek | 30301 | 301013 | 10 | 5 |
| Meteor Darbesi | 30601 | 301043 | 40 | 5 |

Yetenek kimliği ile ağaç düğümü kimliği farklı kayıtlardır. Açılma sütunu vikide gösterilen değerdir. Bu değerin harcama veya puan koşulu olarak nasıl hesaplandığı ayrıca doğrulanmadı.

## Seçili pasif düğümler

| Etki | Düğüm | Açılma değeri | Azami kademe | Kaynakta gösterilen değer |
|---|---:|---:|---:|---|
| Ateş hasarı | 301021 | 20 | 10 | Ateş hasarı +100 |
| Azami can | 301032 | 30 | 10 | Azami can +10 |

Gösterilen artışın kademe başına mı yoksa toplam mı olduğu bu incelemede doğrulanmadı. Hasar katsayıları, bekleme süreleri ve kaynak maliyetleri için yetenek ayrıntısı gerekir.

## Güçlü yönler ve sınırlamalar

Büyücü elementsel alan hasarı rolüyle tanımlanır. Başlangıç kritik oranı altı kahraman içinde en yüksektir. Ateş, soğuk ve şimşek geliştirmelerinin ağaçta ayrı görünmesi, element tercihlerini değerlendirmeyi sağlar.

Başlangıç canı ve zırhı düşüktür. Düşman dirençleri ve alan hedefleme ayrıntıları bilinmeden bütün bölümlerde en iyi hasar rolü olduğu söylenemez.

## Takım sinerjisi hakkında çıkarım

Şövalye veya Rahip ile birlikte kullanımı dayanıklılık açısından incelenebilir. Korucu farklı hasar türü sağladığından element direnci yüksek düşmanlarla karşılaşmada karşılaştırma için uygundur. Bu öneriler eşit koşullarda yapılmış oyun testi sonuçları değildir.

## Noob Ways için deney önerisi

Kalabalık dalga ve tek hedef karşılaşmalarını ayrı ölçün. Aynı ekipmanda ortalama dalga süresiyle birlikte Büyücünün hayatta kalma oranını kaydedin. Aynı bölüm, benzer ekipman ve eşit koşu sayısı kullanın. Sonuçları ortalama ve başarısızlık oranıyla birlikte değerlendirin.

## Kaynak

Taskbar Hero topluluk vikisi, tr~heroes/sorcerer/. Seçili düğümler tüm yetenek ağacını kapsamaz.

## Bir aktif yeteneğin ayrıntı incelemesi

Ateş Topu için kaynak kimliği tr~skills/active/30101-fireball/.

Mermi çarptığında ateş alan hasarı oluşturur. Bekleme süresi sayısal olarak verilmedi.

| Ölçüt | Kaynak değeri |
|---|---|
| Etkinleşme | Bekleme süresi |
| Etki türü | Ateş |
| Vuruş tipi | Mermi ve alan |
| Menzil | 950 |
| Ölçekleme tablosu seviye 1 | 2700 |
| Ölçekleme tablosu seviye 5 | 3700 |
| Ölçekleme tablosu seviye 10 | 4950 |

Yetenek ayrıntı sayfası 10 seviyelik değer gösterirken kahraman ağacında azami kademe 5 görünür. Bu farkın oyun içindeki nedeni doğrulanmadı. Tablodaki tüm seviyelerin oyuncu tarafından açılabildiği varsayılmamalıdır. Menzilin fiziksel birimi belirtilmedi.
