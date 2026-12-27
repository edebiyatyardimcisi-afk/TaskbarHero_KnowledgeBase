# Sistem bazında tasarım kararları

Yerel araştırma ve Noob Ways prototipi üzerinden tasarım değerlendirmesi. Öneriler uygulanmadı. Yerel proje incelemesi docs/GDD.md, src/game/data.js, src/game/rules.js ve src/game/combat.js dosyalarına dayanır. Zorluklar mevcut prototip için göreli tahmindir.

## Otomatik savaş

**Gözlem** Otomatik çatışma takım kararlarının sonucunu gösterir. Kaynak kimliği tr~mechanics/.

**Amaç ve fayda** Oyuncunun takım ve ekipman seçimine odaklanması.

**Risk** Yenilgi nedeni gizli kalırsa gelişim kararı rastgeleleşir.

**Göreli uygulama zorluğu** Düşük

**Noob Ways önerisi** Mevcut savaş günlüğünde alınan hasarı, etkin iyileştirmeyi ve yetenek tetiklerini ayrı özetle.

**Ölçüm** Savaş süresi, düşen kahraman ve etkin iyileştirme miktarı.


## Otomatik kuşanma

**Gözlem** TBH otomatik kuşanma algoritması doğrulanmadı. Yerel prototipte autoEquipBest bulunur. Kaynak kimliği Yerel proje veya doğrulanmamış kaynak kapsamı.

**Amaç ve fayda** Tekrarlı ekipman yönetimini azaltmak.

**Risk** Tek puan destek rolünün iyileştirme katkısını gözden kaçırabilir.

**Göreli uygulama zorluğu** Düşük

**Noob Ways önerisi** Seçilen eşyanın rol ağırlıklarını ve değiştirilen eşya farkını göster. Eşit puanda mevcut eşyayı korumayı sınayarak kararsız değişimleri azalt.

**Ölçüm** Kuşanma öncesi ve sonrası rol katkısı, değiştirilen eşya sayısı.


## Eşya kilidi ve envanter

**Gözlem** Kaynak toplu simya öncesi saklanacak eşyaların kilitlenmesini önerir. Kaynak kimliği tr~cube/.

**Amaç ve fayda** Değerli eşyanın yanlış tüketilmesini azaltmak.

**Risk** Farklı işlemler farklı kilit kuralları uygularsa oyuncu korunduğunu sanabilir.

**Göreli uygulama zorluğu** Orta

**Noob Ways önerisi** Kilit kuralını satış, otomatik satış ve sentez için ortak tanımla. Önizlemede tüketilecek kimlikleri göster.

**Ölçüm** Yanlış tüketim sayısı, reddedilen işlem ve envanter doluluk süresi.


## Sentez ve üretim

**Gözlem** TBH aynı nadirlikten dokuz girdiyi sentezler. Yerel prototip üçlü sentez kullanır. Kaynak kimliği tr~cube/.

**Amaç ve fayda** Fazla ganimeti gelişim hedefine dönüştürmek.

**Risk** Rastgele sonuçta oyuncu çok sayıda girdinin kaybını adaletsiz bulabilir.

**Göreli uygulama zorluğu** Orta

**Noob Ways önerisi** Üçlü sentezi koru ve hangi girdilerin tüketileceğini göster. Çıktı aralığını ve varsa altın ücretini belirt.

**Ölçüm** Sentez başına harcanan kaynak, hedef eşyaya ulaşma süresi.


## Ganimet ve sandık

**Gözlem** Kaynak kutu ile bölüm ilişkilerini veriden çıkarır. Kesin düşme oranları doğrulanmadı. Kaynak kimliği tr~tools/drops/.

**Amaç ve fayda** Farklı bölümlere dönmek için hedef yaratmak.

**Risk** Sandık içi yüzdeyi düşme yüzdesi sanmak yanlış beklenti oluşturur.

**Göreli uygulama zorluğu** Orta

**Noob Ways önerisi** Düşme, açma ve içerik seçimini ayrı olaylar olarak kaydet. Yalnız doğrulanan olasılığı göster.

**Ölçüm** Başarılı temizleme başına sandık ve hedef eşya sayısı, örnek büyüklüğü.


## Kahraman gelişimi

**Gözlem** Kahramanlar farklı başlangıç değerleri ve rollerle tanımlanır. Kaynak kimliği tr~heroes/.

**Amaç ve fayda** Uzun vadeli takım yatırımı sağlamak.

**Risk** Seviye, ekipman ve rün katkısı birleşince güç kaynağı anlaşılmayabilir.

**Göreli uygulama zorluğu** Düşük

**Noob Ways önerisi** Seviye artışı önizlemesinde temel değer ile ekipman, yıldız ve rün katkısını ayrı göster.

**Ölçüm** Seviye artışının hasar ve hayatta kalma süresine etkisi.


## Yıldız ve kahraman parçaları

**Gözlem** TBH yıldız yükseltme kuralı doğrulanmadı. Yerel projede kahramana özgü parça ve yıldız sistemi vardır. Kaynak kimliği Yerel proje veya doğrulanmamış kaynak kapsamı.

**Amaç ve fayda** Belirli kahramana yatırım yapma hedefi vermek.

**Risk** Şansa bağlı parça dağılımı bazı kahramanları uzun süre geride bırakabilir.

**Göreli uygulama zorluğu** Düşük

**Noob Ways önerisi** İlk beş parçalık eşik ile sonraki yükseltmelerin gerçek maliyetini ayrı göster. Eksik parçanın hangi kahramana ait olduğunu belirt.

**Ölçüm** Kahraman başına sonraki yıldıza ulaşma süresi ve bekleme dağılımı.


## Yetenek seçimi

**Gözlem** Kaynak aktif ve pasif düğümler ile farklı tetikleme biçimleri gösterir. Kaynak kimliği tr~skills/.

**Amaç ve fayda** Rolleri belirginleştirmek ve savaş çeşitliliği sağlamak.

**Risk** Çok sayıda eşzamanlı seçenek dengeleme ve arayüz yükü oluşturur.

**Göreli uygulama zorluğu** Orta

**Noob Ways önerisi** Mevcut aktif yeteneğin yanına rol başına iki küçük alternatif prototiple. Tetikleme koşulunu ve etkiyi önizlemede açıkla.

**Ölçüm** Yetenek seçimine göre etkin hasar, iyileştirme ve tercih oranı.


## Rün ağacı

**Gözlem** TBH rünleri hesap genelinde pasif etkiler ve yuva açılımlarıyla ilişkilendirir. Kaynak kimliği tr~runes/.

**Amaç ve fayda** Savaş dışında uzun vadeli seçimler sunmak.

**Risk** Tek baskın rota alternatif dalları işlevsiz bırakabilir.

**Göreli uygulama zorluğu** Orta

**Noob Ways önerisi** Yerel düğümleri savaş, ekonomi ve takım açılımı hedefleriyle grupla. Maliyet ve önceki düğüm koşulunu satın alma öncesinde göster.

**Ölçüm** Dal seçimi dağılımı, düğüm başına harcanan altın ve bölüm sonucu.


## Kaynak ekonomisi

**Gözlem** Simya eşyayı altın ve Küp deneyimine dönüştürür. Yerel proje kendi satış ve gelişim maliyetlerini kullanır. Kaynak kimliği tr~cube/.

**Amaç ve fayda** Eşya birikimini harcamaya ve ilerlemeye bağlamak.

**Risk** Altın üretimi harcamaları çok aşarsa seçeneklerin maliyeti önemsizleşir.

**Göreli uygulama zorluğu** Orta

**Noob Ways önerisi** Bölüm bazında kazanılan ve harcanan altını ayrı kaydet. Altın, deneyim ve parça hedefleri için ölçülmüş koşu sürelerini karşılaştır.

**Ölçüm** Saatlik net altın, kaynak bakiyesi, bölüm başına harcama.


## Bölüm ve boss ilerlemesi

**Gözlem** Act sonu karşılaşması için Ruh Taşı gerektiği ve başarısızlıkta tüketilmediği bildirilir. Kaynak kimliği tr~stages/.

**Amaç ve fayda** Gelişimi belirgin karşılaşmalarla sınamak.

**Risk** Giriş kaynağı başarısız denemede kaybolursa oyuncu denemekten kaçınabilir.

**Göreli uygulama zorluğu** Orta

**Noob Ways önerisi** Yerel boss girişinde kaynak tüketim anını önceden açıkla. Başarısızlıkta kaynağın korunmasını prototip seçeneği olarak değerlendir.

**Ölçüm** Boss deneme sayısı, başarı oranı ve tekrar kaynak toplama süresi.


## Çevrimdışı ilerleme

**Gözlem** TBH çevrimdışı ödül açılımı ve sekiz saat üst sınırı bildirir. Kaynak kimliği tr~runes/.

**Amaç ve fayda** Oyuncunun oturum süresini esnek tutmak.

**Risk** Çevrimiçi ve çevrimdışı verim dengesi aşama seçimlerini etkileyebilir.

**Göreli uygulama zorluğu** Orta

**Noob Ways önerisi** Eklenmesi düşünülürse süre sınırını ve ödül hesabını dönüş ekranında göster. Hangi takımın esas alınacağını önceden belirle.

**Ölçüm** Aynı süre için çevrimiçi ve çevrimdışı net kaynak oranı.


## Prestij

**Gözlem** Yerel proje Kraliyet Tacı ile sıfırlama ve kalıcı çarpan tanımlar. TBH için prestij doğrulanmadı. Kaynak kimliği Yerel proje veya doğrulanmamış kaynak kapsamı.

**Amaç ve fayda** Uzun vadeli yeniden ilerleme hedefi sağlamak.

**Risk** Sıfırlama kapsamı belirsizse oyuncu ilerleme kaybından çekinebilir.

**Göreli uygulama zorluğu** Orta

**Noob Ways önerisi** Sıfırlanacak ve korunacak kaynakları, kazanılacak tacı ve beklenen etkisini onay ekranında listele.

**Ölçüm** İlk yeniden ilerleme süresi, prestij sonrası kaynak değişimi ve iptal oranı.


## Arayüz ve geri bildirim

**Gözlem** Yerel prototip otomatik savaş ve kaynak işlemlerini gösterir. TBH arayüzünün tüm ayrıntıları gözlemlenmedi. Kaynak kimliği Yerel proje veya doğrulanmamış kaynak kapsamı.

**Amaç ve fayda** Kararların sonucunu ve sonraki adımı anlaşılır kılmak.

**Risk** Çok fazla istatistik küçük ekranda okunabilirliği azaltabilir.

**Göreli uygulama zorluğu** Düşük

**Noob Ways önerisi** Savaş özetinde en önemli üç sonucu göster, ayrıntıları genişletilebilir tut. Nadirliği renk yanında metinle de belirt.

**Ölçüm** Yenilgi nedenini bulma süresi ve yanlış eşya işlemi sayısı.


## Uygulama sırası

1. Önce eşya tüketimi ve otomatik kuşanma önizlemesini doğrulayın. Yanlış tüketim azalırken işlem süresinin artıp artmadığını ölçün.
2. Savaş geri bildirimini ve kaynak kayıtlarını ekleyin. Aynı takımın aynı bölümdeki koşularında savaş süresi ve net kazancı karşılaştırın.
3. Sonra rün ve yetenek alternatiflerini küçük gruplarda deneyin. Seçimlerin tüm oyuncular için tek bir üstün rotaya dönüşüp dönüşmediğine bakın.
4. Prestij ve çevrimdışı ilerleme için sıfırlama kapsamını ve ödül hesabını ayrı test edin. Oyuncuya gösterilen değerler kaydedilen sonuçla uyuşmalı.

Ölçümler öneridir. Bu incelemede oyun içi deney çalıştırılmadı ve öneriler oyun koduna uygulanmadı.
