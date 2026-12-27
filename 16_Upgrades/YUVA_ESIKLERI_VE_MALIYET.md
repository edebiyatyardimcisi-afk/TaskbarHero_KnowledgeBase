# Yuva eşikleri ve söküm maliyeti

## Doğrulanmış işlem bilgileri

Küp sayfasında süsleme, oyma ve yazıt bağımsız geliştirme türleri olarak açıklanır. Süsleme için mücevher tek özellik sağlar. Oyma canavar malzemesiyle iki özellik ilişkisi kurar. Yazıt parşömenden rastgele bir özellik ekler. Eşyanın taban özellikleriyle yuva katkıları ayrı izlenmelidir.

| İşlem | Küp seviyesi | Küp sayfasındaki eşya koşulu |
|---|---:|---|
| Süsleme | 8 | Nadir ve üzeri |
| Söküm | 10 | Eşya kuşanılmamış olmalı |
| Oyma | 15 | Ölümsüz ve üzeri |
| Yazıt | 25 | Arkane ve üzeri |

Küp seviyesi işlemin açılmasını, eşya derecesi ise işlem için eşyanın uygunluğunu etkiler. İki koşul ayrı kontrol edilmelidir. Kaynak kimliği tr~cube/.

## Yuva sayısı ile uygunluk

Derece tablosunda yuvalar süsleme, oyma ve yazıt sırasıyla gösterilir. Nadir için 1 / 1 / 0, Ölümsüz için 2 / 2 / 1, Arkane için 3 / 2 / 1 görünür. Nadir derecedeki oyma yuvası, Küp sayfasının oyma için bildirdiği Ölümsüz eşiğiyle örtüşmez. Tablo sayısının kullanılabilir yuva mı, başka bir kapasite mi gösterdiği doğrulanmadı. Bu nedenle Nadir eşyada oymaya izin verildiği sonucu çıkarılamaz. Kaynak kimliği tr~grades/.

## Söküm ve kaynak tüketimi

Sökümde malzeme kaybolur ve altın ödenir. Küp tablosunda etki kademesi yükseldikçe ücret artar. Birinci kademede süsleme 100, oyma 200, yazıt 400 altındır. Beşinci kademede sırasıyla 1.500, 3.000 ve 6.000 altın; onuncu kademede 50.000, 100.000 ve 200.000 altın gösterilir.

Tabloda oyma bedeli aynı kademedeki süslemenin iki, yazıtınki dört katıdır. Üçüncü taraf malzeme değeri ve kazanım süresi bu altın hesabına dahil değildir. Pazar için tüm yuvaların sökülmesi gerektiği bildirilir. Diğer pazar uygunluk koşulları ayrıca kontrol edilmelidir.

## Tasarım çıkarımı

Oyuncunun kararı yalnız yeni özelliğin gücüne bağlı değildir. Eşya daha sonra değiştirilecekse malzemenin tüketimi ve söküm ücreti de önem kazanır. Özellikle yüksek kademede toplam maliyetin görünmesi, geçici ekipmana kaynak harcama kararını anlaşılır kılar.

## Noob Ways için öneri

İlk prototipte tek bir yuva türüyle başlayın. Uygunluk kontrolünde Küp açılımı, eşya derecesi, boş yuva ve malzeme ayrı gösterilsin. Söküm önizlemesinde kaybolacak malzeme ve ücret açıkça yazılsın. Yetersiz altın, kuşanılmış eşya ve uygun olmayan derece durumlarında kaynak tüketilmediğini test edin. Bu maddeler tasarım önerisidir.

Seçili değerler GELISTIRME_VERI.json dosyasında tutulur.
