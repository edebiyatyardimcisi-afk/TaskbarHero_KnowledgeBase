# Savaş değerlerini okuma

## Doğrulanmış bilgi

Mekanikler sayfası saldırı hasarı, saldırı hızı ve kritik değerlerinden beklenen saldırı hasarını hesaplar. Kahraman kayıtlarındaki seviye 1 değerleri aşağıdaki hesapların girdisidir. Tablo yalnız temel saldırıyı karşılaştırır.

| Kahraman | Hasar | Hız | Kritik şansı | Kritik çarpanı | Hesaplanan DPS | Can | Zırh |
|---|---:|---:|---:|---:|---:|---:|---:|
| Şövalye | 2 | 0,90 | %2,5 | 1,40 | 1,82 | 130 | 45 |
| Korucu | 1 | 1,00 | %4 | 1,50 | 1,02 | 60 | 8 |
| Büyücü | 2 | 0,55 | %5 | 1,65 | 1,14 | 50 | 5 |
| Rahip | 1 | 0,90 | %2 | 1,40 | 0,91 | 95 | 30 |
| Avcı | 2 | 0,70 | %4,5 | 1,55 | 1,43 | 70 | 15 |
| Katil | 2 | 0,70 | %2,5 | 1,80 | 1,43 | 115 | 40 |

Hesap saldırı hızı × hasar × (1 + kritik olasılığı × (kritik çarpanı − 1)) biçimindedir. Örneğin Şövalye için 0,90 × 2 × (1 + 0,025 × 0,40) = 1,818 olur. Görüntülenen değer iki ondalığa yuvarlanmıştır.

## Hasar alırken

Mekanikler sayfası kaçınma, blok, direnç, zırh, yüzdesel azaltma ve sabit emilim sırasını verir. Blok hasarı yarıya indirir. Wiki en düşük hasarı 1 olarak bildirir. Zırh etkisinin vuruş ve bölüm düzeyine bağlı olduğu belirtilir. Tam zırh eğrisi doğrulanmadığı için zırh puanını doğrudan hasar azaltma yüzdesine çevirmek mümkün değildir.

## Kaynaktan çıkarılan sonuç

Avcı ile Katil aynı yuvarlanmış temel DPS değerine sahiptir. Can ve zırhları farklıdır. Bu eşitlik tuzak, kanama, can çalma, hareket ve hedefe erişim katkılarının eşit olduğunu göstermez. Şövalye tablodaki en yüksek can ve zırha sahiptir. Bu değerler tek başına hangi takımın daha hızlı bölüm bitireceğini belirlemez.

## Noob Ways için ölçüm önerisi

Aynı bölümde aynı ekipman bütçesiyle birden fazla koşu kaydedilebilir. Her koşuda bitirme süresi, verilen hasar, alınan hasar, iyileştirme ve hedefe erişemeden geçen süre ayrı tutulabilir. Başarısız koşular ayrıca sayılmalıdır. Böylece yalnız başarılı koşuları ölçmenin yaratacağı yanlılık görünür olur.

## Sınırlar

Yetenek hasarı, savunma ve hedef dağılımı tabloya katılmamıştır. Kritik şansının yüzde yüz üzerindeki davranışı doğrulanmamıştır. Değerler oyun istemcisinde bağımsız olarak sınanmamıştır.

## Kaynak kayıtları

Mekanikler sayfası, kahraman sayfaları Şövalye, Korucu, Büyücü, Rahip, Avcı ve Katil. Yerel yapılandırılmış kayıt bölümü heroes.
