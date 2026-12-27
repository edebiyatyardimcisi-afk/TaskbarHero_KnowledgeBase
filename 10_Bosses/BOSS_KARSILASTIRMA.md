# Boss karşılaşmalarını karşılaştırma

## Kapsam

Bu inceleme Normal zorluktaki dört bölümün özetine dayanır. Bölüm diziliminde boss olarak gösterilen Goblin Hırsızı, Act sonu karşılaşmasıyla aynı kategoriye alınmadı. Act sonu bölümleri 1-10, 2-10 ve 3-10 olarak belirtilir. Kaynak kimliği her bölüm için VERI.json içindedir.

| Boss | Bölüm | Can | Saldırı | Boss altını | Boss deneyimi |
|---|---|---:|---:|---:|---:|
| Goblin Hırsızı | 1-1 | 45 | 10 | 15 | 15 |
| İskelet Kralı | 1-10 | 1.050 | 50 | 500 | 36 |
| Çölün Hükümdarı | 2-10 | 1.850 | 80 | 500 | 12 |
| Arkhon Morkar | 3-10 | 2.550 | 70 | 500 | 1 |

Bu değerler bölüm sayfalarındaki tek boss satırından gelir. Bölüm özetindeki altın ve deneyim değerlerine ayrıca eklenip eklenmedikleri doğrulanmadı. Örneğin 1-10 için bölüm özeti 3.250 altın ve 1.332 deneyim gösterir. Boss satırındaki 500 altın ve 36 deneyim ayrı tutulmalıdır.

## Karşılaşmaların ayrımı

Goblin Hırsızı 1-1 bölümünde diğer düşmanlarla birlikte listelenir. Üç Act sonu özetinde ise yalnız bir boss satırı görünür. Bu sayfalarda dalga alanı boş ve özet öldürme sayısı sıfırdır. Dizilimde boss bulunduğu için sıfır değerini karşılaşmanın olmadığı şeklinde yorumlamayın.

İskelet Kralı, Çölün Hükümdarı ve Arkhon Morkar için can değerleri artar. Saldırı değerleri aynı sırada 50, 80 ve 70'tir. Daha ileri bölümün tek vuruşta mutlaka daha fazla hasar vereceği sonucu çıkmaz. Saldırı sıklığı, alanı ve özel etkileri doğrulanmadı.

Act sonu karşılaşması için kaynak bir Ruh Taşı gerektiğini belirtir. Başarısız denemede tüketilmediği, başarılı tamamlamada tüketildiği bildirilir. Bu kuralın 1-1 gibi diğer boss karşılaşmalarına uygulandığı doğrulanmadı. Taş kazanım olasılığı da belirlenmedi.

## Noob Ways için tasarım çıkarımı

Can ve saldırı değerini artırmak tek başına karşılaşmanın zorluğunu açıklamaz. Aynı takımın hayatta kalma süresini, alınan hasarı, iyileştirme ihtiyacını ve temizleme süresini ayrı kaydetmek yararlıdır. Özel saldırı bilgisi yokken faz sistemi varsayılmamalı. Kendi oyununuzda giriş kaynağı kullanılacaksa başarısızlıkta tüketim kuralını oyuncuya önceden göstermek kayıp beklentisini azaltabilir. Bu bir tasarım önerisidir.

## Erişim sınırı

Boss ayrıntı sayfalarına yapılan önceki istekler 403 ile sonuçlandı. Bu incelemede o sayfalar yeniden denenmedi. Fazlar, dirençler, özel saldırılar ve diğer zorlukların istatistikleri bilinmiyor.
