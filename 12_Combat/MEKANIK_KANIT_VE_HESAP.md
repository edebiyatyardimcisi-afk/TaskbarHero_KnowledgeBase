# Savaş hesabında kaynak ve kanıt ayrımı

## Stat birikimi

Mekanikler sayfası statı taban ve sabit katkıların toplamına toplamsal oran grubunu uygulayıp her çarpımsal etkeni ayrıca çarparak gösterir. Birim oranlar hesapta ondalık biçimde kullanılır. Sayfa uygulama sırasını taban, eşya, öznitelik, pasif, hesap durumu, durum etkisi, güçlendirme yeteneği ve çevre olarak verir.

Varsayımsal bir örnekte taban 100, sabit katkı 20, toplamsal katkılar yüzde 10 ve yüzde 15, ayrı çarpımsal katkı yüzde 20 olsun. Sonuç 120 × 1,25 × 1,20 = 180 olur. Bu örnek oyun içinden ölçülen bir değer değildir. Her statın hangi bonusu hangi grupta kullandığı ayrıca doğrulanmalıdır.

## Kritik ve beklenen hasar

Kaynak kritik oranını taban kritik ile sabit katkının toplamını katsayı grubuyla çarparak tanımlar. Beklenen temel saldırı DPS'si saldırı hızı × saldırı hasarı × (1 + kritik olasılığı × (kritik çarpanı − 1)) olarak verilir.

Şövalye ekipmansız seviye 1 için saldırı 2, hız 0,9, kritik şansı yüzde 2,5 ve kritik hasar yüzde 140 görünür. Bu değerlerle 0,9 × 2 × (1 + 0,025 × 0,40) = 1,818 olur. Sayfadaki 1,82 değeriyle yuvarlama düzeyinde uyuşur.

Kaynak kritik şansının yüzde 100'ü aşabildiğini belirtir. Formülün yüzde 100 üzerindeki olasılıkları oyun içinde nasıl yorumladığı doğrulanmadı. Yetenekler, hedef değişimi ve hareket nedeniyle gerçek savaş DPS'si temel saldırı hesabından farklı olabilir.

## Direnç ve azaltma

Kaynağın sırası kaçınma, blok, direnç, zırh, yüzdesel azaltma, sabit emilim ve alt sınır biçimindedir. Kaçınma hasarı sıfırlar, blok hasarı yarıya indirir. Direnç için verilen örnekte eksi 40 direnç alınan hasarı yüzde 40 artırır. Zırhın etkisi vuruş ve bölümle değişir, azalan getirisi ve üst sınırı vardır. Tam eğri verilmez. Yüzdesel azaltma kalan hasara uygulanır, sabit emilim çıkarılır.

Varsayımsal 100 hasarlı bir vuruş bloklanır ve kaynak örneğindeki eksi 40 direnç etkisi uygulanırsa zırh öncesi 100 × 0,5 × 1,4 = 70 kalır. Yalnız örnek için zırh sonrası çarpanı 0,8, sonraki azaltmayı yüzde 25 ve sabit emilimi 5 seçersek 70 × 0,8 × 0,75 − 5 = 37 olur. Zırhın 0,8 çarpanı gerçek oyun formülünden türetilmedi.

Kaynak hasar için en az 1 alt sınırı bildirir. Kaçınma adımında ayrıca 0 hasar belirtilir. Kaçınmanın alt sınırla etkileşiminin motor içindeki ayrıntısı açık değildir. Direnç üst sınırının sayısal değeri, zırh eğrisi ve farklı direnç türlerinin birlikte uygulanma kuralları bu okumada doğrulanmadı.

## Kaynak içindeki belirsizlik

Durum etkileri özetinde Chill için saldırı ve hareket hızında yüzde 3 azalma yazarken değiştirici tablosunda aynı adla yüzde 30 görünür. Bu fark düzeltilmiş kabul edilmedi. Etki süresi özette 4 saniyedir. Oyun içi kontrol olmadan iki değerden biri kesin seçilemez.

## Noob Ways için çıkarım

Hasar olayında başlangıç değeri, tetiklenen savunma adımı ve kalan değer ayrı kaydedilirse oyuncu sonucun nedenini görebilir. Önerilen testler kaçınma, blok, negatif direnç, yüksek zırh, emilim ve alt sınırı ayrı senaryolarda sınamalı. Bu öneri yerel tasarım içindir.

## Kaynak kimlikleri

- tr~mechanics/
- tr~heroes/knight/
