# Mekanik olaylarını denetleme

## Noob Ways için önerilen kayıtlar

Bu bölüm tasarım önerisidir. Aşağıdaki olay dizisi Taskbar Hero uygulamasının iç kodunu göstermez.

1. Savaş başladığında bölüm, takım ve ekipman sürümünü kaydedin.
2. Öldürme ve ödül olaylarını ayrı tutun. Bir düşmanın yenilmesi her zaman belirli bir eşyanın düşeceği anlamına gelmez.
3. Eşya dönüşümünde seçilen kimlikleri, işlem türünü, harcanan kaynağı ve sonucu kaydedin.
4. İşlem reddedilirse girdilerin değişmediğini sınayın. Başarılı işlemde aynı girdinin ikinci kez tüketilmesini önleyin.
5. Yeni rün veya ekipman sonrası koşuları önceki yapılandırmadan ayrı karşılaştırın.

## Kontrol senaryoları

| Senaryo | Beklenen doğrulama |
|---|---|
| Yetersiz sentez girdisi | İşlem reddedilir ve eşya kaybı olmaz |
| Boss denemesi başarısız | Taskbar Hero için bildirilen taş tüketmeme kuralı ayrı sınanır |
| Çevrimdışı süre sınırı aşıldı | Ödül hesabında süre sınırı görünür olur |
| Kutu içeriği ve düşüş oranı ayrıldı | İki olasılık tek değer olarak gösterilmez |
| Rünle takım yuvası açıldı | Yeni yuva ve mevcut takım durumu ayrı izlenir |

Bu senaryolar henüz çalıştırılmadı. Taskbar Hero için kaynak anlatımına dayanan beklenti, Noob Ways için ise önerilen davranış olarak değerlendirilmelidir.
