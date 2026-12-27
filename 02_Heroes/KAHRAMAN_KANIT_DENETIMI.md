# Kahraman ve yetenek kanıt denetimi

## Kapsam

Yerel 02_Heroes, 04_Skills ve 22_Structured_Data içindeki kayıtlar, 99_Research_Logs içindeki incelenen kaynak kimlikleriyle karşılaştırıldı. Ağ isteği ve oyun testi yapılmadı. Denetim mevcut kayıtların kendi aralarındaki tutarlılığını ölçer. Birbiriyle uyumlu kayıtlar bağımsız oyun doğrulaması sayılmaz.

## Sayılar ve kimlikler

| Kayıt | Sayı | Anlam |
|---|---:|---|
| Yapılandırılmış kahraman | 6 | Şövalye, Korucu, Büyücü, Rahip, Avcı, Katil |
| Genel yetenek profili | 7 | Altı örnek ve ek Delici İtme profili |
| Kahraman ayrıntısındaki aktif düğüm | 18 | Her kahraman için üç seçili kayıt |
| Kahraman ayrıntısındaki pasif düğüm | 12 | Her kahraman için iki seçili kayıt |
| Ana verideki ağaç düğümü | 11 | 04_Skills içindeki ağaç profilleriyle aynı kimlikler |
| YETENEK_VERI içindeki düğüm | 9 | Bunların ikisi kahraman ayrıntısında da bulunur |

Kahraman ayrıntısındaki 30 düğüm, ana verideki 11 düğüm ve YETENEK_VERI içindeki 9 düğüm birlikte kimliğe göre tekilleştirildiğinde 40 farklı düğüm verir. Kesişimde 401003, 401021, 401022, 401043, 501022, 501023, 501033 ve 501071 ana veriyle kahraman ayrıntısında bulunur. 401004 ve 501003 ise YETENEK_VERI ile kahraman ayrıntısında ortaktır. Bu toplam bütün oyun ağacının büyüklüğü değildir.

Aktif yetenek kimliği ve ağaç düğümü kimliği ayrı tutulmalıdır. Örneğin İyileştirme yeteneği 40101, düğümü 401003 olarak kayıtlıdır. Aynı şekilde Şarj Tuzağı 50401 ve 501023 kimlikleriyle gösterilir. Ana veride ve ayrıntıda ortak olan dört aktif düğümün adı, açılma değeri ve azami seviyesi uyumludur. YETENEK_VERI içindeki iki ortak aktif düğümde de ad, açılma değeri ve azami seviye uyumludur.

## Seviye ve istatistikler

Altı kahramanın başlangıç istatistikleri kahraman ayrıntısı ve ana veri arasında aynı. Ekipmansız seviye 1 değerlerinden saldırı hızı × saldırı × (1 + kritik olasılığı × (kritik çarpanı − 1)) ile hesaplanan DPS, iki ondalığa yuvarlandığında altı kayıtta da bildirilen DPS ile uyuşur. Bu hesap yetenek ve hedefe erişim etkilerini içermez.

Altı aktif örneğin yetenek kimliği kaynak kimliğinin sayısal bölümündeki kimlikle uyuşur. Ayrıntı sayfaları 1–10 ölçekleme değerleri içerirken ağaçta azami kademe 5 olarak kayıtlıdır. 6–10 düzeylerinin oyuncu tarafından açılabildiği doğrulanmadı. Bu değerler oyuncunun erişilebilir gelişim eğrisi olarak kullanılmamalıdır.

## Kanıt ayrımları ve düzeltmeler

1. Ana verideki ilk altı genel yetenek kaydında kimlik boş, kaynak yalnız yetenek dizinidir. Kahraman ayrıntısında aynı adlar için aktif ve düğüm kimlikleri bulunur. Bunlar yeni birer yetenek olarak sayılmadan, ad ve kahraman eşlemesiyle ilişkilendirilebilir. Doğrudan ayrıntı kaynağı incelenmişse o kimlik kullanılmalı.
2. Önceki kayıtlarda İyileştirme için hedefin azami canı kesinleştirilmişti. Ana profil ve yetenek notları belirsizliği yansıtacak şekilde düzeltildi. Azami canın sahibi doğrulanmadı.
3. Önceki kayıtlarda Şarj Tuzağı için elementsel hasar alınması kesin tetikleyici gibi anlatılmıştı. Ana profil ve yetenek notları düzeltildi. İlgili etkin yeteneğin tetikleme koşulu doğrulanmadı.
4. Delici İtme için YETENEK_KARARLARI ölçekleme biriminin doğrulanmadığını bildirir. Ayrıntı verisi sayıları birimsiz saklar. Açıklama ile sayısal tablonun ilişkisi ayrı kanıt alanına kaydedilmeli ve 5/10 üst sınır farkı korunmalı.
5. Rahip için ücretsiz ek içerik ve 500 coin ile açılma birlikte geçer. Bunların farklı açılma yolları olup olmadığı yerel kayıtlarda açıklanmadı. Erişim bedeli kesinleştirilmemeli.

## Kaynak izi

Ana verideki kahraman, yetenek ve 11 düğüm kaydının kaynak kimlikleri incelenen kaynak listesinde bulunur. Altı seçili aktif ayrıntısının kimlikleri de listede bulunur. Genel dizin kaynağı, tekil yeteneğin bütün davranışını kanıtlamaz. Aynı kaynak kimliğini kullanan Markdown ve JSON kayıtları bağımsız doğrulama değildir.

Denetimde kullanılan kaynak kimliklerine örnekler

- tr~heroes/knight/
- tr~heroes/priest/
- tr~heroes/hunter/
- tr~skills/
- tr~skills/active/10101-piercing-thrust/
- tr~skills/active/40101-heal/

Bu denetim hiçbir mevcut kaydı değiştirmedi. Önerilen düzeltmeler sonraki veri düzenlemesinde kaynak düzeyinde ele alınmalıdır.
