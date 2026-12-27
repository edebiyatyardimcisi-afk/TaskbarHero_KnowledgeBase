# Noob Ways uyarlama önerileri

Yerel proje incelemesi C:\Users\amilc\Desktop\three-js\noobs-ways\docs\GDD.md, C:\Users\amilc\Desktop\three-js\noobs-ways\src\game\data.js ve C:\Users\amilc\Desktop\three-js\noobs-ways\src\game\rules.js dosyalarına dayanır. Proje dört sınıf, üç takım yuvası, beş eşya derecesi, üçlü sentez, kahraman shard'ı, rünler ve prestij tanımlar. Bunlar TBH doğrulaması değildir.

| Öncelik | Öneri | Gerekçe ve ölçüm |
|---|---|---|
| 1 | Eşya kilidi ve toplu işlem önizlemesini değerlendir | Yanlış tüketilen değerli eşya sayısını izle. |
| 2 | Otomatik kuşanma kararını rol bazında açıkla | Sadece toplam puanın destek rolünü bozup bozmadığını test et. |
| 3 | Farm hedeflerini altın, XP ve materyal olarak ayır | Aynı takımın ölçülen temizleme süreleriyle karşılaştır. |
| 4 | Rün ve yıldız katkılarını ayrı göster | Oyuncunun güç artışının kaynağını anlayıp anlamadığını ölç. |
| 5 | Prestiji isteğe bağlı, önizlemeli tut | Sıfırlanacak ve korunacak değerleri listele. |

Prototipte autoEquipBest ve autoSell zaten vardır. Ücretsiz veya premium kararını bu araştırma değiştirmez. Öneriler yalnız dokümantasyondur, oyun koduna uygulanmadı.

## Dosyalar

- KABUL_OLCUTLERI.md
- KUP_VE_KOLEKSIYON_KARARLARI.md
- MEVCUT_KURAL_VE_KARARLAR.md
- VERI.json
- equipment_decisions.md
- progression_pilot.md
