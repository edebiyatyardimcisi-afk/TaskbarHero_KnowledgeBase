# Üç aktif yeteneğin ayrıntı karşılaştırması

## Kaynakta bildirilen bilgiler

| Yetenek | Kahraman | Etkinleşme | Hasar etiketi | Vuruş | Menzil | Ağaç açılma değeri |
|---|---|---|---|---|---:|---:|
| Kalkan Hücumu | Şövalye | Bekleme süresi | Fiziksel | Yakın dövüş | 900 | 0 |
| Aegis Alanı | Şövalye | Bekleme süresi | Fiziksel | Alan | 150 | 20 |
| Ateş Topu | Büyücü | Bekleme süresi | Ateş | Mermi, alan | 950 | 0 |

Kalkan Hücumu ileri hareket ve temas edilen düşmanlara fiziksel hasar ile açıklanır. Aegis Alanı yakın müttefikleri koruyan bir aura olarak açıklanır. Ateş Topu hedefe çarpınca alan etkisi oluşturan ateş saldırısıdır. Aegis kaydının hasar etiketi fiziksel görünürken açıklamasının korumaya odaklanması, bu etiketten doğrudan hasar verildiği sonucunu çıkarmayı engeller.

Kaynak kimlikleri tr~skills/active/10201-shield-charge/, tr~skills/active/10401-aegis-field/ ve tr~skills/active/30101-fireball/.

## Ölçekleme ve sınırlar

| Kimlik | Düzey 1 | Düzey 5 | Düzey 10 | Tablodaki düzey başına fark |
|---|---:|---:|---:|---:|
| 10201 | 3.000 | 4.200 | 5.700 | 300 |
| 10401 | 500 | 1.100 | 1.850 | 150 |
| 30101 | 2.700 | 3.700 | 4.950 | 250 |

Değerler ayrıntı tablosundan alınmıştır. Sayfanın açıklaması ilk düzey değerini yüzde işaretiyle gösterir. Bu gösterimin oyun içindeki normalleştirmesi doğrulanmadı. Özellikle koruma değerinin 500 görünmesi, hasarın yüzde 500 engellendiği anlamında yorumlanmamalıdır.

Üç ayrıntı tablosu on düzey gösterirken kahraman ağacı üçü için de azami düzeyi 5 olarak bildirir. Oyunda 6–10 düzeylerinin erişilebilirliği doğrulanmadı. Bu nedenle karşılaştırmada 5. düzey ve 10. düzey ayrı gösterilir.

Sayfaların sıra alanları sırasıyla 500, 600 ve 400'dür. Alanın anlamı ve zaman birimi doğrulanmadığı için bunlar bekleme süresi olarak kullanılmadı. Gerçek bekleme süresi, kaynak tüketimi, etki süresi ve hedef sınırı bu sayfalarda doğrulanmadı.

## Tasarım çıkarımı

Kalkan Hücumu hareket ile hasarı ilişkilendirir. Aegis Alanı koruma katkısının müttefik konumuyla birlikte değerlendirilmesini gerektirir. Ateş Topu için tek hedefteki sonuç ile birden çok hedefi etkileyen sonuç farklı olabilir. Bu çıkarımlar kesin hedef seçme ya da çarpışma algoritmasını kanıtlamaz.

## Noob Ways deney önerisi

1. Aynı takım ve düşman düzeninde bir seferde tek yeteneği değiştirin.
2. Etkinleşme sayısını, etkilenen hedef sayısını, önlenen hasarı ve temizleme süresini ayrı kaydedin.
3. Menzil ve etki büyüklüğü için hedeflerin yakın ve uzak olduğu iki düzen sınayın. Oyunda ölçülmeyen süreleri sabit kabul etmeyin.

Yapılandırılmış değerler AKTIF_AYRINTI_VERI.json dosyasındadır. Öneriler oyun koduna uygulanmadı.
