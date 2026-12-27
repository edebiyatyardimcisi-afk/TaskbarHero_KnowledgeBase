# Envanter işlemlerini ayırma

## Kaynakta doğrulananlar

Küp sayfasında simya, sentez, üretim ve geliştirme ayrı işlemlerdir. Simya eşya karşılığında altın ve Küp deneyimi verir. Sentez aynı dereceden dokuz girdiyi tek çıktıya dönüştürür. Çıktının seviyesi seçim alanıyla belirlenir. Yüksek derecelerde sonuç aynı derecede kalabilir.

Toplu simya için otomatik doldurma seçeneği anlatılır. Saklanacak eşyanın Alt ile tıklanarak kilitlenmesi önerilir. Kilidin her işlemde nasıl uygulandığı, tüm istisnalar ve geri alma davranışı incelenen kayıtlardan doğrulanmadı.

Söküm işlemi kuşanılmamış eşya gerektirir. Sökülen malzeme tüketilir ve altın ücreti vardır. Ücret, malzemenin türü ve kademesine göre değişebilir. Pazar için yuvaların boşaltılması gerektiği Küp sayfasında belirtilir. Eşyanın pazarda satılabilirlik koşullarının tamamı doğrulanmadı.

Rün ağacında depolamayla ilişkili açılımlar ve otomatik kutu açma ile ilişkili düğümler anlatılır. Otomatik kutu açma, eşyanın otomatik kuşanıldığına ilişkin kanıt sağlamaz. Kapasitenin başlangıç değeri, artış miktarı ve dolulukta düşen eşyanın akıbeti bu çalışmada doğrulanmadı.

Kaynak kimlikleri tr~cube/, tr~guide/cube-alchemy/, tr~mechanics/ ve tr~runes/.

## Açık kalan davranışlar

| İşlem | Bilinen | Doğrulanamayan |
|---|---|---|
| Eşya toplama | Bölüm ve kutu kayıtları olası kaynakları gösterir | Otomatik toplamanın koşulları ve doluluk davranışı |
| Kilit | Alt ile tıklama ve toplu simya öncesi kullanım önerisi | Kilidin sentez, söküm ve pazar işlemlerindeki tüm etkileri |
| Kuşanma | Söküm için kuşanılmamış eşya gerekir | Otomatik seçim, karşılaştırma ölçütü ve yuva değiştirme sırası |
| Satış | Simya eşyayı altın ve Küp deneyimine dönüştürür | Ayrı otomatik satış sisteminin koşulları |
| Sentez | Dokuz aynı dereceli girdi, tek çıktı | Her sürümdeki kesin sonuç dağılımı ve kilitli girdiye verilen yanıt |
| Söküm | Eşya kuşanılmamış olmalı, malzeme tüketilir | Bütün kademe ücretleri ve işlem başarısızlığının ayrıntıları |

Otomatik satış ve otomatik kuşanma için burada bilgi bulunmaması oyunda bulunmadıklarını kanıtlamaz.

## Yerel Noob Ways karşılaştırması

Yerel rules.js içindeki autoEquipBest, açık takım üyelerini ve silah, zırh, kalıntı yuvalarını sırayla değerlendirir. Başka bir kahramanda kuşanılmış adayları atlar. Eşit puan, mevcut seçimi değiştirmek için yeterli değildir. Puan, nadirlik sırası ile role bağlı stat ağırlıklarından hesaplanır. Kahramanların işlenme sırası aynı aday için sonucu etkileyebilir.

Otomatik satış ayarı nadirlik seçimine bağlıdır. Satış etkinse yeni ganimetin seçilen nadirliği doğrudan altına çevrilebilir. Simya işlevi kuşanılmış eşyayı reddeder. Toplu simya kuşanılmamış ortak ve ortak olmayan eşyaları seçer. Yerel sentez üç kuşanılmamış aynı dereceli girdiyi envanter sırasıyla seçer. Bu davranışlar TBH için doğrulama değildir.

Yerel sabitler envanterde 60 eşya ve sentezde 3 girdi tanımlar. Yeni eşya ekleme dalı dolu envanteri kontrol eder. Bu gözlem, bütün kullanıcı arayüzü akışlarının doluluk uyarısını gösterdiğini kanıtlamaz.

## Tasarım önerileri ve denetim

1. Kilitli eşyanın kuşanma, satış ve sentez için ayrı kuralları açık olsun. Silici işlemler için ortak bir uygunluk denetimi kullanılsın.
2. Toplu işlem önizlemesi seçilecek eşya kimliklerini, elde edilecek altını ve boşalacak alanı göstersin. İşlem anında eşya durumu yeniden kontrol edilsin.
3. Otomatik kuşanma önizlemesinde eski ve yeni eşya ile rol puanı farkı gösterilsin. İki kahramanın aynı eşyayı istemesi ayrıca sınansın.
4. Kapasite sınırında bir ganimetin kaybolması, bekletilmesi veya doğrudan satılması açık bir ürün kararı olsun. Seçilen davranış kayıt altına alınsın.
5. Kilitli, kuşanılmış ve eşit puanlı adaylarla ayrı testler çalıştırılsın. Sentezde yetersiz girdi ve dolu envanter sınırları ölçülsün.

Bu maddeler Noob Ways önerileridir. Oyun kodunda değişiklik yapılmadı. İşlem arayüzleri oyun içinde çalıştırılmadı.
