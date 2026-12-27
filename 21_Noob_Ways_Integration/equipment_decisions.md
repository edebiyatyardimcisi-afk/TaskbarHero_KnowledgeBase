# Ekipman kararlarının görünür kılınması

## Mevcut proje

Noob Ways data.js üç eşya yuvası tanımlar. rules.js içindeki scoreItemForHero kahramana göre puan üretir. autoEquipBest etkin takım üyelerini sırayla gezer, her yuvada başka bir kahramanın taktığı eşyayı atlar ve daha yüksek puanlı adayı seçer. Eşit puan mevcut seçimi değiştirmez. Bu yöntem sıraya bağlıdır ve bütün takımın toplam değerinin en yüksek olmasını garanti etmez.

Sentez aynı nadirlikte takılı olmayan ilk üç uygun eşyayı seçer. Otomatik satış nadirlik ayarlarına dayanır. Bu durum oyuncunun özel olarak saklamak istediği bir eşyanın korunması ihtiyacını doğurur. Bu bölümdeki öneriler proje değişikliği olarak uygulanmadı.

## Önerilen akış

1. Oyuncu otomatik kuşanmayı çalıştırmadan önce eski ve yeni eşya adlarını görür.
2. Her değişimde rol puanına katkı yapan istatistikler ve fark gösterilir. Hasar kazancı ile can kaybı ayrı belirtilir.
3. Aynı eşya iki kahramana öneriliyorsa dağıtım sırası görünür olur. İlk sürümde mevcut seçim algoritması korunur.
4. Sentez ve satış öncesinde seçilecek eşyalar listelenir. Kilit eklenecekse kuşanma, satış ve sentez aynı kilit kuralını kullanır.
5. İşlem onaylandıktan sonra oyuncuya kullanılan girdiler ve ortaya çıkan sonuç gösterilir.

## Kabul ölçütleri

| Durum | Beklenen sonuç |
|---|---|
| Aynı puanlı aday | Mevcut kuşanma korunur ve gereksiz değişim yapılmaz |
| İki kahramanın istediği tek eşya | Eşya aynı anda iki yuvaya atanmaz |
| Şifacı için yüksek saldırı, düşük dayanıklılık | Puan gerekçesi gösterilir ve oyuncu manuel seçimi yapabilir |
| Üç uygun sentez girdisi yok | Envanter değişmez ve eksik sayı açıklanır |
| Kilitli eşya | Kilit özelliği uygulanırsa satış ve sentez girdilerine alınmaz |

## Risk ve öncelik

İlk adım yalnız açıklama ve önizlemedir. Daha sonra kilit desteği eklenirse eski kayıtların yeni alanı olmadan yüklenmesi de sınanmalıdır. Takım çapında en iyi dağılım araması ancak sıranın ölçülebilir bir sorun olduğu görülürse değerlendirilir. Ölçümde aynı envanteri farklı takım sıralarıyla çalıştırıp toplam puanı ve rol bazında sonucu karşılaştırın.

## Kaynaklar

Yerel proje data.js, rules.js. Araştırma kayıtları auto_equip, drop_inference ve cube_conversion. Tasarım önerileri Noob Ways için bağımsız değerlendirmedir.
