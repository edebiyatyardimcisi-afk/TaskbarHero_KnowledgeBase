# Düşman istatistikleri ve bölüm ilişkileri

## Kaynakta bildirilen değerler

İngilizce düşman tablosundaki seçili kayıtlar DUSMAN_VERI.json dosyasına işlendi. Kimlik, can, saldırı, saldırı hızı, altın ve deneyim değerleri birbirinden ayrı tutuldu. Sayfadaki en iyi çiftlik bölümü sütunu bölüm kodu ve temizleme başına ilgili düşman sayısını gösterir. Bu sayı düşmanın altın veya deneyim ödülü değildir.

| Düşman | Kimlik | Can | Saldırı | Saldırı hızı | Altın | Deneyim |
|---|---:|---:|---:|---:|---:|---:|
| Goblin | 10021 | 35 | 15 | 0,5 | 12 | 12 |
| Yarasa | 10031 | 15 | 10 | 0,9 | 10 | 5 |
| Ork | 10041 | 65 | 14 | 0,8 | 15 | 15 |
| Ork Savaşçısı | 10042 | 95 | 16 | 0,75 | 20 | 20 |
| Seçkin Ork | 10043 | 185 | 17 | 0,65 | 35 | 35 |
| Yeti | 30021 | 320 | 12 | 0,7 | 20 | 20 |
| Kar Dağı Okçusu | 30042 | 70 | 20 | 1,3 | 10 | 5 |

Kaynak kimliği en~monsters/. Türkçe ayrıntı sayfaları bu yedi kaydın her biri için ayrıca okunmadı. Türkçe adlar açıklayıcı çevirilerdir. Saldırı hızının birimi bu tabloda açıkça doğrulanmadı. Element, menzil, direnç ve özel davranış bilgisi bu satırlardan çıkarılmadı.

## Bölümle ilişki

Kaynak Ork ve Ork Savaşçısı için 4106 kodlu bölümde temizleme başına 145, Seçkin Ork için aynı kodda 87 gösterir. Bu, tek bir koşuda üç düşmanın da belirtilen sayıda çıkacağını garanti etmez. Kaynak kimliği en~monsters/.

Normal 1-3 bölümünde Ork ayrıca bölüm diziliminde yer alır. Kaynak kimliği tr~stages/1103-wasteland/. Bölüm özeti ile dizilimdeki toplamlar uyuşmadığından dizilim sayıları doğrulanmış gerçek dalga sayısı olarak kullanılmamalıdır.

Balçık, Goblin Hırsızı ve Goblin Şamanı için ayrı Türkçe ayrıntı kayıtları vardır. İlk ikisinin hasar türü fiziksel, Şaman'ınki ateş olarak gösterilir. Şaman'ın menzil değeri 800 iken Hırsız'ınki 170'tir. Menzilin ölçü birimi ve hedef seçme davranışı doğrulanmadı. Kaynak kimlikleri tr~monsters/10011-slime/, tr~monsters/10022-goblin-thief/ ve tr~monsters/10023-goblin-shaman/.

## Çıkarım

Seçkin Ork'un canı sıradan Ork'a göre yaklaşık 2,85 kat, ödülü ise yaklaşık 2,33 kattır. Bu karşılaştırma tek bir düşmanın ham değerlerine dayanır. Savunma, takım hasarı ve hedef seçimi bilinmeden savaş süresi veya saatlik kazanç hesaplanamaz.

Bir hedef için önerilen bölüm kodunu kullanırken temizleme başına sayı ile temizleme süresini birlikte değerlendirmek gerekir. Örneğin hedefin temizleme başına sayısı K, ölçülen ortalama süre T saniye ise saatlik tahmin 3.600 × K / T olur. Yükleme, bekleme ve başarısız koşular süreye katılmalıdır.

## Noob Ways için deney önerisi

1. Aynı takımın Ork benzeri dayanıklı ve Yarasa benzeri düşük canlı düşmanlarla karşılaşmasını ayrı ölçün.
2. Can, saldırı ve hareket değişkenlerini birer birer değiştirin. Temizleme süresi, alınan hasar ve hedef değiştirme sayısını kaydedin.
3. Menzilli düşmanın hedefleme kuralı tasarlanacaksa konum ve hedef seçimini ayrıca gözleyin. TBH'nin bu kuralı burada doğrulanmadı.
4. Düşman ödülü ve bölüm ödülünü ayrı kaydedin. İkisini toplamadan önce bölüm ödülünün düşman ödüllerini içerip içermediğini kontrol edin.

Bu deneyler tasarım önerisidir ve oyun içi ölçüm sonucu içermez.
