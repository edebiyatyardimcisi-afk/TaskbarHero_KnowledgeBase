# Avcı ayrıntılı değerlendirmesi

## Kaynakta bildirilen başlangıç durumu

Rol Tuzak ve menzilli hasar. Ekipman Arbalet ve cıvata. Erişim Ücretli ek içerik. Aşağıdaki değerler ekipmansız seviye 1 içindir.

| Ölçüt | Değer |
|---|---:|
| DPS | 1.43 |
| Saldırı | 2 |
| Saldırı hızı | 0.7 |
| Kritik şansı | %4.5 |
| Kritik hasar | %155 |
| Can | 70 |
| Zırh | 15 |
| Hareket | 750 |

## Seçili aktif yetenekler

| Yetenek | Yetenek kimliği | Ağaç düğümü | Açılma değeri | Azami kademe |
|---|---:|---:|---:|---:|
| Patlayıcı Bolt | 50101 | 501003 | 0 | 5 |
| Şarj Tuzağı | 50401 | 501023 | 20 | 5 |
| Arbalet Kulesi | 50501 | 501033 | 30 | 5 |

Yetenek kimliği ile ağaç düğümü kimliği farklı kayıtlardır. Açılma sütunu vikide gösterilen değerdir. Bu değerin harcama veya puan koşulu olarak nasıl hesaplandığı ayrıca doğrulanmadı.

## Seçili pasif düğümler

| Etki | Düğüm | Açılma değeri | Azami kademe | Kaynakta gösterilen değer |
|---|---:|---:|---:|---|
| Soğuk hasarı | 501022 | 20 | 10 | Soğuk hasarı +150 |
| Saldırı hızı | 501071 | 70 | 10 | Saldırı hızı +40 |

Gösterilen artışın kademe başına mı yoksa toplam mı olduğu bu incelemede doğrulanmadı. Hasar katsayıları, bekleme süreleri ve kaynak maliyetleri için yetenek ayrıntısı gerekir.

## Güçlü yönler ve sınırlamalar

Avcı arbalet, tuzak ve menzilli hasar rolüyle tanımlanır. Ateş ve soğuk hasarı geliştirmeleri ayrı düğümlerdedir. Başlangıç kritik oranı Korucu'nun değerinden biraz yüksektir.

Ücretli ek içerik olarak gösterilir. Tuzakların tetiklenme ve kule hedef seçme koşulları bu kaynak özetinde doğrulanmadı. Düşman yerleşimi katkıyı değiştirebilir.

## Takım sinerjisi hakkında çıkarım

Şövalye ve Rahip ile uzun karşılaşmada menzilli hasar katkısı ölçülebilir. Büyücü ile elementsel katkı karşılaştırılırken yetenek kullanım sıklığı da kaydedilmelidir. Bu öneriler eşit koşullarda yapılmış oyun testi sonuçları değildir.

## Noob Ways için deney önerisi

Aynı boss için Avcı ve Korucu kullanılan iki takımda ortalama savaş süresini karşılaştırın. Tuzak etkinleşmelerini ve bossun hareketini ayrı kaydedin. Aynı bölüm, benzer ekipman ve eşit koşu sayısı kullanın. Sonuçları ortalama ve başarısızlık oranıyla birlikte değerlendirin.

## Kaynak

Taskbar Hero topluluk vikisi, tr~heroes/hunter/. Seçili düğümler tüm yetenek ağacını kapsamaz.

## Bir aktif yeteneğin ayrıntı incelemesi

Patlayıcı Bolt için kaynak kimliği tr~skills/active/50101-explosive-bolt/.

İsabet sırasında patlayan ve alan ateş hasarı veren bir atış olarak tanımlanır. Tetikleme için gereken saldırı sayısı verilmedi.

| Ölçüt | Kaynak değeri |
|---|---|
| Etkinleşme | Saldırı sayısı |
| Etki türü | Ateş |
| Vuruş tipi | Mermi |
| Menzil | 1100 |
| Ölçekleme tablosu seviye 1 | 4840 |
| Ölçekleme tablosu seviye 5 | 6880 |
| Ölçekleme tablosu seviye 10 | 9430 |

Yetenek ayrıntı sayfası 10 seviyelik değer gösterirken kahraman ağacında azami kademe 5 görünür. Bu farkın oyun içindeki nedeni doğrulanmadı. Tablodaki tüm seviyelerin oyuncu tarafından açılabildiği varsayılmamalıdır. Menzilin fiziksel birimi belirtilmedi.
