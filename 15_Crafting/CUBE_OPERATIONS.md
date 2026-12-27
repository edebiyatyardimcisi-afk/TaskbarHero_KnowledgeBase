# Küp işlemleri ve girdi tüketimi

## Doğrulanmış bilgiler

Küp kahraman seviye 4'te açılır. Başlangıçta simya ve sentez kullanılabilir. Küp seviye 5'te rastgele ekipman veya aksesuar üretimi açılır. Kahraman seviyesi ile Küp seviyesi farklı ilerleme değerleridir.

| İşlem | Girdi | Çıktı veya sonuç |
|---|---|---|
| Simya | Eşya | Altın ve Küp deneyimi |
| Sentez | Aynı dereceden dokuz eşya | Tek eşya |
| Üretim | İşleme özgü gereksinimler | Rastgele ekipman veya aksesuar |

Sentezde çıktı seviyesinin seçildiği bir alan bulunur. İlk kademelerde yükselme ağırlıklı sonuçlar anlatılır. Yüksek kademelerde aynı derecede kalma ve daha fazla derece yükselme olasılığı bulunur. Kesin oranların bütün sürümlerde geçerli olduğu doğrulanmadı.

## İşlem seçiminin analizi

Simya, saklanmayan eşyayı başka bir kaynağa çevirmek için kullanılır. Sentezde dokuz girdinin tüketilmesi tek bir sonuca karşılık gelir. Çıktı daha yüksek derecede olsa bile gereken yuva veya istatistikte olacağı garanti edilemez. Üretimin maliyeti ve sonuç dağılımı ayrı değerlendirilmelidir.

Bir eşyanın hem simya getirisi hem de sentez girdisi olarak değeri bulunabilir. Aynı eşya iki işlemde kullanılamaz. Karşılaştırmada oyuncunun ihtiyaç duyduğu altın ile hedeflenen ekipman arasındaki fırsat maliyeti dikkate alınabilir.

## Noob Ways için tasarım önerisi

Yerel proje üçlü sentez kullanır. Üç girdi ile dokuz girdinin benzer sonuç vereceği varsayılmamalı. Önizlemede girdi kimlikleri, derece, varsa ücret ve olası çıktı aralığı gösterilebilir. Sonuç rastgeleyse yükselme garantisi yalnızca gerçekten varsa belirtilmeli.

Testte yetersiz girdi, farklı derece, kuşanılmış eşya ve tam envanter durumları ayrı ele alınmalı. Başarısız doğrulamada hiçbir girdi tüketilmemeli. Girdi tüketimi ve çıktı ekleme tek işlem olarak doğrulanmalı. Bunlar önerilen davranışlardır.

## Kaynak kayıtları

Taskbar Hero, cube; guide/cube-alchemy. Yerel Noob Ways, src/game/data.js ve src/game/rules.js.
