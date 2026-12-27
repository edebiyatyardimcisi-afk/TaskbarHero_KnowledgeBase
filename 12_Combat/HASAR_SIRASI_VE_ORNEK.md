# Hasar sırası ve örnek hesaplar

## Kaynakta bildirilen sıra

Mekanikler sayfası gelen hasar için kaçınma, blok, direnç, zırh, yüzdesel hasar azaltma ve sabit emilim adımlarını sıralar. Kaçınma gerçekleşirse hasar sıfırdır. Blok için hasarın yarıya indiği belirtilir. Zırhın etkisi vuruş büyüklüğü ve bölüm düzeyiyle değişir, azalan getirisi ve bir sınırı vardır. Kesin zırh eğrisi açıklanmadığı için bir zırh puanını sabit azaltma yüzdesi sayamayız.

Sayfa en az 1 hasar tabanı da verir. Kaçınmada sıfır ve hasar tabanı arasındaki uygulama ayrıntısı açıklanmadığından bu tabanı kaçınılan vuruşa uygulamak için kanıt yoktur. Yuvarlama sırası ayrıca doğrulanmadı. Kaynak kimlikleri tr~mechanics/ ve en~mechanics/ .

## Sayısal örnek

Aşağıdaki değerler öğretim için seçilmiştir. Bir düşmanın doğrulanmış hasar tablosu değildir.

| Adım | Örnek sonuç |
|---|---:|
| Başlangıç hasarı | 100 |
| Kaçınma gerçekleşmedi | 100 |
| Blok gerçekleşti | 50 |
| Örnek direnç etkisi hasarı %40 artırdı | 70 |
| Zırh için varsayılan %20 azaltma | 56 |
| Diğer azaltma için varsayılan %20 | 44,8 |
| Sabit emilim için varsayılan 5 | 39,8 |

Zırhın %20 azaltma ürettiği varsayılmıştır. Kaynaktaki zırh değerinden bu yüzdeyi hesaplayan bir formül verilmedi. Bir başka vuruşta kaçınma olursa örneğin geri kalanını uygulamak gerekmez. 39,8 değeri yuvarlama öncesi sonuçtur.

## Toplamsal ve çarpımsal katkılar

Kaynak son istatistiği taban ve sabit katkıların toplamı, toplamsal oranların bir artı toplamı ve ayrı çarpanlar üzerinden tanımlar. Örnek olarak taban 100, sabit katkı 20, toplamsal bonuslar %15 ve %25, çarpımsal bonuslar %10 ve %20 seçilirse sonuç 120 × 1,40 × 1,10 × 1,20 = 221,76 olur. Bu değer gerçek bir eşya için doğrulanmadı.

Yetenek, eşya ve rün katkılarını yanlış gruba yazmak aynı değerlerle farklı sonuç üretir. Kaynak katkıların kökenini taban, eşya, özellik, pasif, hesap rünü, durum etkisi, güçlendirme yeteneği ve çevre olarak sıralar. Bu sıra tek başına her katkının toplamsal mı çarpımsal mı olduğunu belirlemez.

## Kritik ve DPS

Temel saldırılar için beklenen DPS, saldırı hızı × saldırı hasarı × [1 + kritik olasılığı × (kritik çarpanı − 1)] biçiminde gösterilir. Şövalye için 0,9 × 2 × [1 + 0,025 × (1,40 − 1)] = 1,818 olur. Yetenekler, hedef değişimi ve hareket bu basit ortalamaya dahil değildir.

Kritik şansı ve saldırı hızı sınırsız özellikler arasında, direnç, blok, kaçınma ve bekleme azaltması sınırlı özellikler arasında gösterilir. Kritik şansı %100 üzerine çıktığında sonucun nasıl işlendiği bu açıklamadan tek başına çıkarılamaz.
