# Erişim günlüğü

## 27 Aralık 2026

Site haritaları ve robot kuralları herkese açık yanıtlardan incelendi. Kullanım koşulları büyük ölçekli kazımayı ve geniş kapsamlı yeniden yayımlamayı sınırlar. Toplu içerik indirme döngüsü kurulmadı. Kaynak kimlikleri bağlantı içermeden yerel kayıtlarda tutulur.

Koşullar 27 Aralık 2026 tarihinde tekrar, tek bir normal sayfa okumasıyla kontrol edildi. Sayfa son güncelleme tarihini 23 Haziran 2026 olarak gösteriyor. Kişisel ve ticari olmayan okuma, bağlantı verme ve paylaşma izni var. Büyük ölçekte kazıma ve izin/kaynak olmadan kapsamlı içeriği yeniden yayımlama için talimat olumsuzdur. Tüm Türkçe sayfaları toplu indirme işlemi yapılmadı.

Bazı sayfalar web aracında doğrudan açılamadı. Seçilen örnekler kategori bağlantıları üzerinden okunabildi. İçeriği okunan kayıtlar reviewed_pages.json dosyasında bulunur.

Üç boss ayrıntı sayfasına yapılan normal HTTP istekleri 403 yanıtı verdi. Bu sayfalara yeniden erişim denenmedi. Kimlikler aşağıda yer alır.

| Kaynak kimliği | Sonuç |
|---|---|
| tr~monsters/10901-skeleton-king/ | HTTP 403 |
| tr~monsters/20901-desert-overlord/ | HTTP 403 |
| tr~monsters/30901-archon-morkar/ | HTTP 403 |

Boss canı ve saldırı değerleri erişilebilen bölüm sayfalarından alınmıştır. Özel saldırı ve faz bilgileri doğrulanmadı.

Tarayıcıda yetenek filtresi 106 kayıttan bekleme süreli 35 kayda geçti ve başlangıç durumuna döndürüldü. Rün sayfasında tablo ve filtreler görüldü. Tarayıcı daha sonra ilgisiz bir adrese yönlendiği için oturum kapatıldı. Diğer filtrelerin, tüm sayfalamaların ve tüm açılır bölümlerin kontrolü tamamlanmadı.

İncelenmemiş kayıtların çoğu için erişim durumu bilinmiyor. Web aracının bir sayfayı açamaması tek başına sunucunun erişimi reddettiğini göstermez.

## Seçili ayrıntı incelemesi

Beş herkese açık ayrıntı veya kategori sayfası normal HTTP okumasıyla 200 yanıtı verdi. Vaha Yolu, Küçük Safir, Yarasa, Kutsal Alan ve Kılıç kategorisi içerikleri yerel notlara işlendi. Toplu tarama yapılmadı.

## Tarayıcı kontrolleri

Farm planlayıcının süre, bonus, model, zorluk ve sıralama kontrolleri Vaha Yolu örneğiyle denendi. Başarım sayfasında nadirlik, sıralama, arama ve sıfırlama kontrol edildi. Sonuçlar ilgili kategori dosyalarına işlendi. Drop Bulucu açılışında tarayıcı ilgisiz bir indirme sayfasına yönlendiği için sekme kapatıldı. İndirme başlatılmadı ve yönlendirme aşılmadı.

## Ek ayrıntılar

Küp, Dereceler, Evcil Hayvanlar ve Başarımlar sayfalarındaki tablolar yerel veri dosyalarında özetlendi. Küp ile Dereceler arasındaki sentez oranı farkı kaydedildi. Üç ayrı araştırma görevi kapsamında Kalkan Hücumu, Aegis Alanı, Ateş Topu, Goblin, Seçkin Ork, Gölge Çayırı ve Uçurumun Merkezi ayrıntıları incelendi. Daha önce okunan Ateş Topu yeni kaynak olarak sayılmadı.

Normal HTTP okumasıyla üç ayrı Türkçe bölüm sayfası daha açıldı: 1104 Ürkütücü Kanyon, 1105 Yanan Köy Girişi ve 1208 Kutsal Mezar. Özet öldürme sayısı ile düşman dizilim toplamı 1105 için 3, 1208 için 32 fark gösterdi. Rol, kutu oranları ve eksik düşme olasılıkları sayfa verisi olarak tutuldu.

Ayrı sayfa okumalarında Ork, Ork Savaşçısı ve İskelet için temel statlar ile her sayfanın gösterdiği 13 bölüm görünümü kaydedildi. Kaynak türü Canavar olmakla bölüm tablosundaki rolün Boss olması arasında ayrım korundu. Farm önerileri ham temizleme başına adetlerdir. Saatlik tahmin veya eşya düşme olasılığı olarak genişletilmedi.

Üç yetenek sayfasında 10301 Karşılık Darbesi, 10501 Kutsal Kılıç ve 20101 Hızlı Ateş için aktivasyon türü, görünür menzil, düzey tablosu ve ağaç üst sınırı okundu. Sayfa 10 düzey gösterirken ağaçta 5 gösterilmesini çözmedik. Kademe değerini belirsizliği varsa hasar veya iyileşme birimine zorlamadık.

Muska kategorisinin adlandırılmış 19 seviye satırı ile dokuz dolu nadirlikteki 272 kayıt sayımı okundu. Seviye adlarını ve kimliklerini tüm nadirlik varyantlarının temel eşya özellikleri olarak kullanmadık.

Miğfer ve çizme kategori sayfalarında 20 seviye satırı ve 10 nadirlik kaydı okundu. Her sayfanın nadirlik sayıları toplam 292. Tablo eşyalarının özellikleri ayrıca ayrıntı sayfasında doğrulanmalıdır.

Yay, arbalet ve balta kategorilerinde 20 adlandırılmış seviye satırı ve 292 kayıt toplamı okundu. Aynı adın farklı kimlikle tekrarlandığı iki durum ve arbalet satırındaki karışık alfabe yazımı kaynak yazımı korunarak not edildi.

## Kullanıcının sağladığı yerel arşiv

Kullanıcı `tbhbilgileri_web` içindeki Türkçe HTTrack arşivini sağladı. Arşiv çevrimdışı işlendi; yeni web isteği gönderilmedi. 790 HTML sayfasından 623 tekil Türkçe rota kaydedildi. Masaüstündeki 349 başlangıç adresinin tamamı arşivde bulundu; liste dışından 274 ek rota da eklendi. Ham sitemap'te 345 Türkçe rota vardır; başlangıç listesindeki dört ek kaynak bağlantı keşfiyle gelmiştir. Bu nedenle arşivde ham sitemap dışında 278 rota bulunur. 167 hashli Drop Bulucu kopyası ile ana sayfa toplam 168 anlık görüntüde aynı tablo kümesini içerdi; tek veri kümesi saklandı.

Arşiv, daha önce normal HTTP isteğinde 403 dönen üç boss ayrıntı sayfasını da içeriyor. Bu sayfalar yalnız mevcut yerel kopyadan işlendi; sunucu isteği tekrarlanmadı.

CUA tarayıcı listesi boş kaldığı ve açık Chrome penceresi küçültüldüğü için CUA ile erişilemedi. İlk sabit portlu headless Chrome girişimi başarısız oldu. Sonraki denemelerde ayrı geçici profil ve loopback DevTools portu kullanıldı; host resolver yerel olmayan host adlarını reddedecek şekilde ayarlandı. Kullanıcı Chrome profili kullanılmadı.

Gerçek Chrome çalışma zamanında 10 tekil wiki sayfasındaki 13 tablo panosu test edildi: 950 filtre birleşimi ve 39 sıralama seçeneği geçti. Her panoda eşleşen/eşleşmeyen arama ile tam sıfırlama ve özgün sıranın geri gelişi geçti. Drop Bulucu dil disclosure ve hamburger menüsünün aç/kapat davranışı da geçti. Farm planlayıcısında 120 satır için sabit süre, XP/altın bonus hesabı, HP oranlı süre, seviye ve zorluk filtresi, altın sıralaması ve sıfırlama geçti; test ayarları izole profilin localStorage alanına kaydedildi. Ham kanıt `17_UI_UX/ETKILESIM_RUNTIME_KANITI.json` içindedir. Geçici Chrome profili kapatıldı ve ona ait hiçbir Chrome süreci kalmadığı doğrulandı.
