# Sınıfların rol ve ekipman ilişkileri

## Doğrulanmış temel değerler

Değerler vikideki ekipmansız seviye 1 profillerinden alınmıştır. Hasar, zırh ve hareket birimlerinin oyun içindeki tüm hesaplama kuralları ayrıca doğrulanmadı. Kaynak kimlikleri tabloda belirtilmiştir.

| Sınıf | Rol | Ekipman çifti | Can | Zırh | Temel DPS | Hareket | Kaynak |
|---|---|---|---:|---:|---:|---:|---|
| Şövalye | Ön saf | Kılıç ve kalkan | 130 | 45 | 1,82 | 950 | tr~heroes/knight/ |
| Korucu | Menzilli fiziksel hasar | Yay ve ok | 60 | 8 | 1,02 | 850 | tr~heroes/ranger/ |
| Büyücü | Elementsel alan hasarı | Asa ve küre | 50 | 5 | 1,14 | 770 | tr~heroes/sorcerer/ |
| Rahip | İyileştirme ve destek | Asa ve ciltli kitap | 95 | 30 | 0,91 | 700 | tr~heroes/priest/ |
| Avcı | Tuzak ve menzilli hasar | Arbalet ve cıvata | 70 | 15 | 1,43 | 750 | tr~heroes/hunter/ |
| Katil | Yakın dövüş ve can çalma | Balta ve küçük balta | 115 | 40 | 1,43 | 850 | tr~heroes/slayer/ |

Ekipman çiftleri kaynakta sınıfın gösterilen ekipmanını ifade eder. Her eşyanın sınıf uyumluluğu ve tüm alternatifler bu tablodan çıkarılamaz. Şövalye için başlangıç erişimi, Rahip için ücretsiz ek içerik, Avcı ve Katil için ücretli ek içerik belirtilir. Rahip sayfasında ayrıca 500 para ile açılma ifadesi vardır. Bu iki erişim yolunun ilişkisi doğrulanmadı.

## Rol karşılaştırması

Şövalyenin başlangıç canı ve zırhı altı profil içinde en yüksek değerdedir. Kaynak, kalkanla ilişkili savunma becerileri de gösterir. İngilizce ağaçta zırh geliştirmesi 101011 kimliğiyle, açılma değeri 10 ve azami seviye 8 olarak görünür. Bu kimlik bir ağaç düğümüdür. Aktif yetenek kimlikleri ayrı tutulmalıdır. Kaynak kimliği en~heroes/knight/ .

Korucu ile Büyücü benzer kırılgan başlangıç değerleri taşır. Korucunun temel saldırı hızı 1, Büyücünün 0,55 olarak verilir. Büyücünün alan hasarı rolü hedef sayısı arttığında farklı bir karşılaştırma gerektirir. Temel DPS, yeteneklerin gerçek savaş katkısını tek başına açıklamaz.

Rahibin düşük temel DPS değeri iyileştirmeyi ölçmez. Rahip ağacında iyileştirme güçlendirmesi 401022 kimliği, açılma değeri 20 ve azami seviye 10 ile gösterilir. Sayısal etkinin birimi ve her kademeye nasıl uygulandığı bu notta doğrulanmadı. Kaynak kimliği tr~heroes/priest/ .

Avcı ile Katil aynı temel DPS değerine sahip görünür. Avcı menzilli tuzaklarla, Katil yakın dövüş ve can çalmayla tanımlanır. Konum, hedef sayısı ve hasar alma durumu farklı olduğunda eşit temel DPS eşit temizleme süresi anlamına gelmez.

## Tasarım çıkarımı

Takım kurma ekranında sınıfın rolü ile katkı türünü ayrı gösterin. Doğrudan hasar, engellenen hasar ve etkili iyileştirme ölçümleri birbirinin yerine kullanılırsa destek sınıfı yanlış değerlendirilebilir. Noob Ways için önerilen bu ölçümler TBH arayüzünün doğrulanmış özellikleri değildir.
