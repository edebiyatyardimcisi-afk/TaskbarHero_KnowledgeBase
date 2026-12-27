# Mekanikler arasında tetikleyici ve kaynak akışı

## Kaynak anlatımından çıkarılan ilişkiler

Bu tablo ayrı sayfalarda bildirilen kuralları bir araya getirir. Oyun istemcisinde olay sırası veya eşzamanlı işlemler ayrıca sınanmadı. Tablodaki girişler ve çıktılar ilişkiyi açıklamak içindir.

| Mekanik | Tetikleyici ve koşul | Girdi | Çıktı | Kaynak |
|---|---|---|---|---|
| Otomatik savaş | Takım savaş bölümüne yerleştirilir | Kahramanlar ve bölüm | Dalga karşılaşmaları | tr~ ve tr~mechanics/ |
| Aktif yetenek | İlgili saldırı sayısı veya bekleme koşulu sağlanır | Yetenek ve hedef | Yeteneğe özgü etki | tr~skills/ |
| Pasif yetenek | İlgili pasif etkin durumdadır | Kahraman gelişimi | İstatistik katkısı | tr~heroes/ |
| Simya | Eşya dönüşüm için seçilir | Eşya | Altın ve Küp deneyimi | tr~cube/ |
| Sentez | Aynı dereceden dokuz eşya seçilir | Dokuz eşya | Bir eşya | tr~cube/ |
| Söküm | Eşya kuşanılmamıştır ve ilgili işlem kullanılabilir | Yuvalı eşya ve altın | Yuva etkisinin kaldırılması, malzemenin kaybı | tr~cube/ |
| Rün | İlgili ağaç açılmış ve düğüm seçilebilir durumdadır | Düğüm için gereken kaynak | Hesap geneli etki veya özellik açılımı | tr~runes/ |
| Bölüm sonu bossu | X-10 karşılaşması için giriş taşı gerekir | Ruh Taşı | Başarıda taş tüketimi | tr~stages/ |
| Çevrimdışı kazanç | İlgili rün açılmıştır ve oyuncu çevrimdışıdır | Süre ve son bölüm bağlamı | Altın ve deneyim, sekiz saat sınırı | tr~mechanics/ |
| Evcil hayvan | İlgili açılma hedefi sağlanır | Hedef ilerlemesi veya ek içerik koşulu | Kalıcı pasif | tr~pets/ |

## Birleşik akış

Savaşın sağladığı ekipman simya veya sentez için girdi olabilir. Simya, altın ve Küp deneyimi yolunu açar. Sentez aynı girdiyi tükettiğinden oyuncu o eşyadan ayrıca simya getirisi alamaz. Eşyanın kilitlenmesi toplu işlemlerde yanlış tüketim riskini azaltmak için anlatılır. Kilidin bütün işlemlere uygulanma kapsamı doğrulanmadı.

Rün ağacı takım yuvasını açabilir. Daha çok yuva takım seçimini genişletir ve yeni takımın temizleme süresi değişebilir. Sürenin iyileşeceği garanti edilmez. Rün yatırımı, takım seçimi ve gerçek süre ölçümü ayrı olaylar olarak izlenmelidir.

## Ganimet çıkarımının sınırı

Düşüş bulucu kutu ailesi, boss durumu ve bölüm düzeyinden olası eşleşmeler çıkarır. Tam ganimet tablosu bulunmadığı için belirli eşyanın kesin düşme oranı doğrulanamaz. Kutu başına içerik olasılığı, düşman başına kutu düşme olasılığından ayrı tutulmalıdır. Kaynak kimliği en~tools/drops/ .

## Saatlik verim

Planlayıcı sabit temizleme süresi veya referans bölümün toplam düşman canına göre ölçeklenen süre kullanır. İkinci yaklaşım düşman canıyla orantılı bir tahmindir. Hareket, hedef seçimi, savaş başarısızlığı ve beklemeler gerçek süreyi değiştirebilir. Kaynak kimliği en~tools/farming/ .

Ölçülen koşularda saatlik getiri, toplam kazanımın toplam geçen saniyeye bölünüp 3.600 ile çarpılmasıyla hesaplanabilir. Başarısız koşuları ve yeniden başlama süresini dışlamak sonucu olduğundan yüksek gösterebilir.

## Açık kalan sınırlar

Hedef seçme önceliği, tam zırh eğrisi, tüm ganimet olasılıkları, otomatik kuşanma puanlaması ve bütün işlem kilitlerinin davranışı doğrulanmadı. Bunlar için kesin çalışma sırası ya da sayı üretilmedi.
