# Sentez maliyet modeli

## Karşılaştırmanın kapsamı

Bu hesap, aynı en düşük dereceden başlayıp her işlemde tam bir derece yükselen yapısal senaryoyu karşılaştırır. Noob Ways yerel kuralı üç kuşanılmamış aynı dereceli girdiyi tüketip bir sonraki dereceyi kesin üretir. TBH sayfası dokuz eşya girdisi bildirir. TBH tablosundaki sentez olasılıkları bu modele alınmadı. Tablonun satır toplamları yüzde 100 etmiyor ve büyük başarının diğer sonuçlarla ilişkisi açıklanmıyor.

Derece adları yalnız sıra eşlemesi içindir. İki oyundaki eşyaların veya ekonomilerin eşdeğer olduğu varsayılmadı. Her oyunda başlangıçtaki bütün eşyaların o oyunun sıradan eşya simya değerinde olduğu varsayılır.

## Kesin bir derece yükseltme varsayımı

Her başarının tam bir derece ilerlettiği varsayılır. Hedefe ulaşmak için birden çok kademeli bir ağaçta taban girdi sayısı b^k olur. b, sentez başına girdi adedidir. k, başlangıç ile hedef arasındaki derece basamağıdır. Toplam sentez işlemi (b^k - 1)/(b - 1) olur.

| Hedef | Derece geçişi | Noob taban eşya | Noob işlem | Noob taban simya karşılığı | Noob hedef simya değeri | TBH taban eşya | TBH işlem | TBH taban simya karşılığı | TBH hedef simya değeri |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nadir olmayan | 1 | 3 | 1 | 36 | 28 | 9 | 1 | 90 | 30 |
| Nadir | 2 | 9 | 4 | 108 | 64 | 81 | 10 | 810 | 90 |
| Efsanevi | 3 | 27 | 13 | 324 | 145 | 729 | 91 | 7.290 | 270 |
| Ölümsüz | 4 | 81 | 40 | 972 | 320 | 6.561 | 820 | 65.610 | 810 |

Taban simya karşılığı, gereken başlangıç eşyalarının hepsi doğrudan simyaya verilseydi sağlayacağı miktardır. Hedef simya değeri, sentezlenen tek çıktının simya değeridir. Aradaki fark sentez kararının simya fırsat maliyetini gösterir. Bu değerler piyasa fiyatı, gerçek gelir veya oyuncunun kazanacağı altın değildir.

## Başarı olasılığı için varsayımsal duyarlılık

TBH için gerçek olasılık atanmamıştır. Sadece girdilerin başarısız denemede tüketildiği varsayılan matematik senaryoları gösterilir. p, tek işlemde tam bir derece yükseltmenin varsayımsal olasılığıdır. Bu varsayım altında k derece ilerlemek için beklenen taban girdi (b/p)^k olur. Beklenen toplam işlem sayısı Σ(b^j / p^(j+1)) formülüdür, j sıfırdan k−1 değerine gider.

| Varsayımsal p | Hedef | Beklenen sıradan girdi | Beklenen işlem |
|---:|---|---:|---:|
| %100 | Nadir olmayan | 9 | 1 |
| %100 | Nadir | 81 | 10 |
| %100 | Efsanevi | 729 | 91 |
| %100 | Ölümsüz | 6.561 | 820 |
| %75 | Nadir olmayan | 12 | 1,33 |
| %75 | Nadir | 144 | 17,33 |
| %75 | Efsanevi | 1.728 | 209,33 |
| %75 | Ölümsüz | 20.736 | 2.513,33 |
| %50 | Nadir olmayan | 18 | 2 |
| %50 | Nadir | 324 | 38 |
| %50 | Efsanevi | 5.832 | 686 |
| %50 | Ölümsüz | 104.976 | 12.350 |

Yüzde 75 ve yüzde 50, yalnızca duyarlılık girdileridir. Kaynak oyunun gerçek sentez oranları olarak okunmamalıdır. Eğer başarısız deneme girdileri tüketmiyorsa bu maliyet formülü geçerli olmaz. TBH için başarısızlığın girdi tüketimi doğrulanmadı.

Tek bir yükseltme basamağında bağımsız denemeler için en az bir başarı olasılığı 1 − (1 − p)^n olur. Bu formül tüm zincirin sonucunu vermez. Basamaklı ilerleme tablosundaki maliyetler, başarısızlığın girdileri tükettiği özel varsayımıyla hesaplanmıştır.

## Kaynak değerleri

Noob satış değerleri yerel RARITY_META alanlarından alınmıştır. TBH taban simya değerleri derece tablosundadır. TBH sentez oranları model dışında bırakılmıştır. Sentez girdileri ve taban değerler için kaynak kimlikleri tr~cube/ ve tr~grades/ .

Hesaplanmış tüm basamaklar ve ara değerler SENTEZ_MALIYET_MODEL.json dosyasındadır.
