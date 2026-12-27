# İlerleme ve ekonomi için deneme planı

## Mevcut proje

data.js dört kahraman sınıfı, üç takım yuvası, beş eşya nadirliği ve rün düğümleri tanımlar. rules.js ilk durumda yalnız savaşçıyı açar. İkinci ve üçüncü yuva rünlerle açılır. Kilitli kahramanları açmak beş shard gerektirir. Açık kahramanın yıldız yükseltme bedeli mevcut yıldız sayısının beş katıdır.

Seviye ilerlemesi için XP eşiği 80 artı mevcut seviyenin bir eksiği ile 45 çarpımından oluşur. Altın maliyeti 22 çarpı 1,24 üzeri mevcut seviyenin bir eksiği olarak hesaplanıp yuvarlanır. Bu değerler Noob Ways kodundandır. Yıldız çarpanı, saldırı ve can hesaplarında ayrıca yer alır.

## Tasarım soruları

- İlk takım yuvası açılana kadar oyuncu altın harcamayı ertelemek zorunda hissediyor mu?
- Shard biriktirme süresi farklı kahramanlar için anlaşılır mı?
- Altınla seviye ve rün alımı arasında gerçek bir tercih oluşuyor mu?
- Prestij sonrasında ilk bölümün yeniden oynanması anlamlı bir değişim hissettiriyor mu?

## Deney düzeni

Başlangıç kaydından üç yol oluşturun. Birinci yolda ilk uygun rün yuvasını önce açın. İkinci yolda kahraman seviyesini önce yükseltin. Üçüncü yolda biriktirme hedefiyle harcamayı erteleyin. Her yol için aynı bölüm dizisini ve aynı başlangıç koşullarını kullanın. Rastgele ödülleri karşılaştırırken çoklu deneme kullanın ve toplam süreyi ayrıca kaydedin.

| Ölçüm | Yorum |
|---|---|
| İlk yeni yuva açılma süresi | Takım çeşitliliğine erişim |
| Bölüm başına net altın | Giriş ve harcama dengesi |
| İlk yıldız için gereken süre | Shard hedefinin erişilebilirliği |
| Boss kazanma oranı | Takımın gelişimle ilerlemesi |
| Aynı bölüme geri dönüş sayısı | Farm ihtiyacı ve duvar etkisi |
| Prestij sonrası önceki konuma dönüş süresi | Sıfırlamanın oyuncuya yükü |

## Öncelik ve risk

Önce mevcut maliyetleri ve sonraki gelişimin katkısını gösterin. Sonra ölçüm sonuçlarına göre yalnız sorunlu eşiği değiştirin. Altın, yıldız ve rün katkılarını birlikte değiştirmek hangi değişikliğin sonuç ürettiğini belirsizleştirir.

Prestij ödülü ve düşman ölçeklemesi ayrı hesaplanır. Uzun vadeli karşılaştırmada hem kahraman gücünü hem düşman büyümesini kaydedin. Sıfırlama öncesi korunan ve silinen alanları oyuncuya açıkça gösterin. Bu plan mevcut kuralların uygulanmış bir değişikliği değildir.

## Kaynaklar

Yerel proje data.js, rules.js ve GDD. Araştırma kayıtları rune_tree, farm_rate ve hero_growth. Tasarım ve ölçüm önerileri Noob Ways içindir.
