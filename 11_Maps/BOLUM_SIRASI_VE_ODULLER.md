# Bölüm sırası ve ödül ilişkileri

## Kampanya yapısı

Kaynak kampanyayı üç bölge, bölge başına on aşama ve dört zorluk olarak gösterir. Toplam 120 aşama bulunur. Normal için seviye aralığı 1–32, Kabus için 33–52, Cehennem için 53–77 ve Azap için 78–95 olarak verilir. Bunlar kaynakta gösterilen aralıklardır. Her aşamanın açılma koşulu bu aralıklardan tek başına çıkarılamaz.

İlk bölgedeki normal aşama sırası Otlak, Gölgeli Çayır, Çorak Arazi, Tekinsiz Kanyon, Yanan Köy Girişi, Rumstreet Meydanı, Şehir Dışları, Mezarlık, Lanetli Toprak ve Karanlık Tahtı olarak özetlenebilir. Türkçe karşılıkların bir kısmı açıklayıcı çeviridir. İlk dört aşamanın gösterilen düzeyleri sırasıyla 1, 2, 3 ve 5'tir. Aşama sırası her adımda tam bir seviye artışı anlamına gelmez.

Kaynak kimliği en~stages/.

## Dalga ve ödül alanları

| Normal aşama | Düzey | Dalga | Özet öldürme | Altın | Deneyim |
|---|---:|---:|---:|---:|---:|
| 1-1 | 1 | 10 | 10 | 140 | 155 |
| 1-2 | 2 | 11 | 22 | 493 | 463 |
| 1-3 | 3 | 11 | doğrulanmadı | 989 | 788 |
| 1-4 | 5 | doğrulanmadı | doğrulanmadı | 1.963 | 2.985 |

1-1 ve 1-3 ayrıntı sayfalarında dizilimdeki adetler ile özet öldürme sayısı arasında uyuşmazlık görülür. Dalga, öldürme ve dizilim adetleri ayrı alanlar olarak saklanmalıdır. 1-4 ödülü çiftlik planlayıcısında da gösterilir. Planlayıcıdaki 30 saniyelik süre varsayımsal girdidir, ölçülmüş temizleme süresi değildir.

Kaynak kimlikleri tr~stages/1101-pasture/, tr~stages/1103-wasteland/, en~stages/ ve en~tools/farming/.

## Boss ilişkisi

Aşama tablosunda 1-1 için Goblin Hırsızı, 1-2 için Goblin Şamanı boss işaretiyle gösterilir. Bölge sonu bossları ayrıca 1-10, 2-10 ve 3-10 aşamalarında listelenir. Kaynak bölge sonuna girişte Ruh Taşı gerektiğini, başarısız denemede taşın tüketilmediğini ve başarılı temizlemede tüketildiğini bildirir. Her bölümdeki boss işaretinin aynı giriş koşuluna sahip olduğu sonucu çıkarılmamalıdır.

Boss satırında belirtilen altın ve deneyimin aşama ödülüne dahil olup olmadığı burada doğrulanmadı. Başarısız denemede diğer kaynakların nasıl işlendiği de bilinmiyor.

## Tasarım çıkarımı ve Noob Ways deneyi

1. Aşama kodunu, zorluğu ve bölgeyi ayrı alanlarda tutun. Bir aşamanın normal ve daha yüksek zorluk karşılıklarını tek kayıt saymayın.
2. Dalga sayısını, düşman dizilimini ve boss giriş koşulunu ayrı tanımlayın. Bossu olan her aşamaya aynı kaynak maliyetini uygulamayın.
3. Aynı takım için ortalama temizleme süresini, başarısızlık süresini ve ödülü kaydedin. Saatlik değeri toplam kazanımı toplam geçen süreye bölüp 3.600 ile çarparak hesaplayın.
4. Bir bölümün altın getirisi yükselirken deneyim getirisi düşebilir. 3-10 özetindeki 644 deneyim, önceki iki bölge sonundan düşüktür. Bu değerin güncel oyun istemcisiyle tutarlılığı ayrıca doğrulanmalıdır.

Seçili yapılandırılmış veriler BOLUM_VERI.json dosyasındadır. Bu deney önerileri oyun içinde uygulanmadı.
