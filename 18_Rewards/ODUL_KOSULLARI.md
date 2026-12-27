# Ödül koşulları ve ölçüm

## Başarımlar

Topluluk vikisi 56 Steam başarımı bildirir. VERI.json seçili hedeflerin koşullarını ve sayfada görülen küresel açılma yüzdelerini ayrı kaydeder. Yüzdeler oyuncunun başarımı açma ihtimali değildir. Steam oyuncuları arasında başarımı açmış görünenlerin oranıdır ve zamanla değişebilir. Sayfanın yüzdeleri hangi tarihte topladığı doğrulanmadı.

BASARIMLAR.csv, 27 Aralık 2026 tarihinde sayfada görülen 56 başarımın adlarını, Türkçe koşul özetlerini ve yüzdelerini içerir. İngilizce nadirlik adları kaynakla karşılaştırmayı kolaylaştırmak için korunmuştur. Bu liste başarımın ek ödülünü veya oyuncuya özel ilerleme sayacını içermez.

İlk bölüm temizliği, toplam altın kazanımı ve sandık açma farklı olay türleridir. Sentez başarımı başarılı sonuçla ilişkilidir. Yalnız sentez düğmesine basılması aynı koşulu sağlamaz. Küp seviyesi ve kahraman seviyesi ayrı gelişim değerleridir. Bir başarım açıldığında oyun içi altın veya eşya verilip verilmediği incelenen sayfada belirtilmedi.

Bazı hedefler daha özel koşullar içerir. Kaynaktaki bir örnek Normal 3-10 Act bossunu üç kişilik takımda iki üye ölmüşken temizlemeyi ister. Bu hedefi sıradan 3-10 tamamlamasıyla aynı olay olarak değerlendirmemek gerekir.

## Bölüm ödülleri

Normal bölüm sayfaları temizleme için altın ve deneyim değerlerini gösterir. Bu değerler bölümün hızını ölçmeden saatlik verime çevrilemez. Özellikle 3-10 sayfasındaki 644 deneyim, 2-10 sayfasındaki 2.808 değerinden düşüktür. Kaynakta görülen değerler korunmuştur. Bu farkın oyun içindeki nedeni doğrulanmadı.

Boss satırındaki ödül ve bölüm özetindeki ödülün nasıl birleştiği belirsizdir. İki alanı doğrudan toplamak çifte sayım yaratabilir. Veride bu nedenle yalnız bölüm özetleri tutuldu.

## Sandık içeriği

1-1 sayfası bölüm bossu sandığı için Ruh Taşı - Normal içeriğini yüzde 0,1 olarak gösterir. Bu, sandığın düşme ihtimalini göstermez. 1-10 sayfasındaki Act Boss Box 1 için Long Crossbow yüzde 5,9 örneği de sandık içi dağılımdır.

Drop Bulucu, kutu ile bölüm ilişkilerinin mevcut aşama ve kutu verilerinden çıkarıldığını bildirir. Kesin düşme tablosu ve düşme oranı doğrulanmadığında sandık içeriğinden düşman başına eşya oranı hesaplanamaz. Olası içerik listesi yama sonrası oyun içi gözlemle kontrol edilmelidir.

## Noob Ways için tasarım önerisi

Başarım kayıtlarında olay türü, eşik, ilk gerçekleşme koşulu ve ek koşullar ayrı saklanabilir. Birikimli altın kazanımı, anlık bakiye ve yalnız simyadan kazanılan altın farklı sayaçlar gerektirir. Koşulların hangisinin çevrimdışı ilerlemede sayıldığı tasarımda açık olmalıdır.

Ödül testinde başarım açılması, bölüm ödülü, sandık düşmesi ve sandık açılması ayrı olaylar olarak kaydedilebilir. Aynı bölümün tekrar bitirilmesi ilk temizleme başarımını yeniden vermemelidir. Bu öneri Noob Ways için test ölçütüdür. Taskbar Hero'nun dahili olay kaydı doğrulanmadı.

Günlük veya haftalık ödül kuralları ve başarımın ek oyun içi ödülü doğrulanmadı.

## Kaynak kimlikleri

- tr~achievements/
- tr~tools/drops/
- tr~stages/1101-pasture/
- tr~stages/1110-throne-of-darkness/
- tr~stages/1210-pharaoh-s-underchannel/
- tr~stages/1310-hell-command-chamber/
