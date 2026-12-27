# Rün ağacında seçim ve ilerleme

## Doğrulanmış bilgiler

Rünler hesap genelinde pasif gelişim olarak tanımlanır ve kahraman seviye 3'te açılır. Kaynak 197 düğüm ve 195 bağlantı bildirir. Dizilim, ekonomi, deneyim, depolama, sandık, savaş, çevrimdışı ilerleme ve Küp gelişimi örneklenen alanlardır. Komuta rünleri ikinci ve üçüncü takım yuvalarının açılmasıyla ilişkilidir. Ağaç sıfırlanabilir olarak anlatılır. Sıfırlama maliyeti doğrulanmadı.

| Aile | Kaynaktaki ilişki | Karar açısından anlamı |
|---|---|---|
| Komuta | Takım yuvaları | Takım kapasitesi seçeneği |
| Servet | Altın üretimi | Kaynak ihtiyacına bağlı tercih |
| Büyüme | Öldürme başına deneyim | Seviye ilerlemesine bağlı tercih |
| Genişleme | Envanter kapasitesi | Sık eşya düzenleme ihtiyacına bağlı tercih |

Aile adı tek başına düğüm maliyetini, ön koşulunu veya etki miktarını göstermez. Bağlantı sayısından tüm düğümlerin tek bir bağlı ağaç oluşturduğu sonucu çıkarılamaz.

## Kaynaktan çıkarılan sonuç

Bir rünün değerini değerlendirmek için oyuncunun o anki darboğazı önemlidir. Altın eksikliği yüzünden ilerleyemeyen oyuncu için ekonomi getirisi, sürekli çantaya dönen oyuncu için kapasite farklı yararlar sunabilir. Bir yuvanın açılması tek başına daha hızlı temizleme garantisi vermez. Yeni kahramanın gelişimi ve takımın aldığı hasar da ölçülmelidir.

## Noob Ways için tasarım önerisi

Mevcut rünlerde yuva açma ve savaş güçlendirmesi bulunur. Arayüzde düğümün mevcut derecesi, sonraki derece etkisi ve maliyeti birlikte gösterilebilir. Tek seferlik yuva açma ile tekrarlanabilir güçlendirmeyi ayırmak yanlış beklentileri azaltır.

Deneyde aynı takım ve aynı aşamada rün öncesi ve sonrası temizleme süresini ölç. Ekonomik rünlerde altın kazanımını ayrı tut. Sıfırlama eklenirse iade edilen kaynak ve etkilenen yuvalar onay öncesinde gösterilmeli. Kaynak oyunun sıfırlama maliyeti bu öneriden çıkarılamaz.

## Kaynak kayıtları

Taskbar Hero, runes. Yerel Noob Ways, src/game/data.js ve src/game/rules.js.
