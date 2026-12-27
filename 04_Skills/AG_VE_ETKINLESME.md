# Yetenek ağacı ve etkinleşme ayrımları

## Kaynakta görülen yapı

Kahraman sayfalarında aktif yetenek ile pasif düğüm ayrı türler olarak gösterilir. Ağaç kaydı açılma değeri ve azami seviye taşır. Aktif yeteneğin kimliği ile ağaç düğümünün kimliği farklı olabilir. Örneğin Rahip'in İyileştirme etkin yeteneği 40101, ilgili ağaç düğümü 401003 olarak görünür. Bu iki kimliği aynı kayıt anahtarı saymak ayrıntı eşlemesini bozabilir.

Rahip ağacında İyileştirme ve Güç Kutsanması için açılma değeri 0, azami seviye 5 olarak gösterilir. Koruma Kutsanması düğümünde açılma değeri 30, azami seviye 5 görünür. Açılma değerinin hangi kaynakla karşılandığı ve her yükseltmenin puan bedeli bu kayıtlarda doğrulanmadı.

Avcı ağacında Patlayıcı Bolt ve Buz Boltu için açılma değeri 0, Şarj Tuzağı için 20 görünür. Bu üç aktif düğümün azami seviyesi 5'tir. Şarj Tuzağı için sınıf açıklaması elementsel hasar alma ile ilişkilendirilen bir tetiklenme bildirir. Tuzağın tetiklenme sıklığı, bekleme süresi ve kapsama alanı bu açıklamadan hesaplanamaz.

## Pasiflerin yorumlanması

| Düğüm | Açılma değeri | Azami seviye | Sayfada gösterilen etki |
|---|---:|---:|---|
| 401021 | 20 | 10 | Bekleme süresi azaltma +20 |
| 401022 | 20 | 10 | Yetenek iyileştirmesi +70 |
| 501022 | 20 | 10 | Soğuk hasarı yüzdesi +150 |
| 501071 | 70 | 10 | Saldırı hızı +40 |

Gösterilen sayıların kademe başına mı yoksa başka bir ölçekte mi olduğu doğrulanmadı. Örneğin +20 değerini doğrudan yüzde 20 kabul etmek için ek kanıt gerekir. Bu değerleri azami seviyeye kadar çarparak toplam güç hesaplanmamalıdır.

## Tetikleme ve ölçüm

Kaynak yetenekleri saldırı sayısına bağlı, bekleme süreli ve sürekli etkili gruplarda gösterir. Delici İtme için saldırı sayısına bağlı etkinleşme bildiriliyor. Aynı yeteneğin ayrıntısında menzil 200, ilk iki seviye değeri 2500 ve 2700 olarak gösteriliyor. Değerin birimi doğrulanmadı. Ayrıntı tablosunda 10 düzey görünürken ağaçta azami 5 gösterilmesi ayrıca açıklama gerektirir.

## Çıkarım

Saldırı sayısına bağlı bir etkide saldırı hızı, aynı süre içinde oluşan tetikleme sayısını değiştirebilir. Bekleme süreli bir etkide süre azaltımının değeri, hedefin hayatta kalma süresine ve etkinleşme sınırlarına bağlıdır. Bu çıkarımlar oyunun kesin tetikleme formülünü kanıtlamaz.

## Noob Ways için deney önerisi

1. Aynı takım, düşman ve ekipmanla yalnız bir yetenek değiştirilsin.
2. Saldırı sayısı, tetikleme sayısı, etkinin hedefleri ve toplam iyileştirme ayrı kaydedilsin.
3. Kısa ve uzun karşılaşmalar ayrı karşılaştırılsın. Toplam hasarın yanında tamamlanma süresi ve başarısızlık oranı ölçülsün.
4. Arayüzde düğüm kimliği, tetikleme koşulu, azami seviye ve birimi doğrulanmış etki değeri ayrı alanlar olsun.

## Kaynak kimlikleri

- tr~skills/
- tr~heroes/priest/
- tr~heroes/hunter/
- tr~skills/active/10101-piercing-thrust/

Seçili ek düğümler YETENEK_VERI.json dosyasında tutulur. Düğüm verileri ile yetenek kimlikleri ayrıdır.
