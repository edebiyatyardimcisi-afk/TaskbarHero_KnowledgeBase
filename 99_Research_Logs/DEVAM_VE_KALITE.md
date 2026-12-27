# Araştırmaya devam ve kalite kontrolü

## Yerel kayıtların görevi

reviewed_pages.json içerik okuması yapılan kaynak kimliklerini ve adlarını tutar. sitemap_urls.json keşif sırasında görülen kimlikleri içerir. access_failures.json yalnız kaydedilmiş erişim hatalarını tutar. Bir kaynağın site haritasında bulunması okunmuş olduğu anlamına gelmez.

Kaynak kimliği dil ve kaynak yolunu bağlantısız biçimde birleştirir. Örneğin tr~cube/ Türkçe Küp sayfasını belirtir. site~ site düzeyindeki kayıtlar içindir. Kimlikler yerel dosya yolu değildir.

url_inventory.csv tüm keşif kayıtlarının durumunu, unreviewed_urls.csv ise içerik incelemesi tamamlanmamış kayıtları gösterir. Erişim hatası almış bir kayıt da inceleme tamamlanmadığı için ikinci listede yer alabilir. Kontrol edilmedi ile erişim reddedildi aynı durum değildir.

## Tekrarlanabilir yerel kontrol

Komutları çalışma alanının kökünden çalıştırın.

1. Üretim gerekmeden mevcut durumu denetlemek için python TaskbarHero_KnowledgeBase/99_Research_Logs/check.py komutunu çalıştırın.
2. Başarılı sonuçta kaynak kimliği, inceleme ve hata sayıları yazılır. Hata olursa komut başarısız çıkış koduyla sonlanır.
3. Yeni doğrulanmış kayıtlar işlendiğinde python TaskbarHero_KnowledgeBase/99_Research_Logs/build.py komutunu çalıştırın. Üretim yerel dosyalardan yapılır.
4. Ardından check.py komutunu yeniden çalıştırın. Rapor ve envanter sayılarını son çıktıyla karşılaştırın.

build.py oluşturduğu profil, indeks, rapor ve yapılandırılmış veri dosyalarını yeniden yazar. Bu dosyalardaki elle yapılmış değişiklikleri önce koruyun. Bölüm klasörlerindeki ek JSON dosyaları section_data.json içine alınır. 22_Structured_Data içindeki dosyalar bu toplama dahil edilmez. Üretici çevrimiçi araştırma yapmaz.

check.py JSON dosyalarının ayrıştırılmasını, CSV kaynak kimliği benzersizliğini, Markdown ve veri dosyalarında bağlantı bulunmamasını denetler. İncelenen ve erişim hatalı kimliklerin envanterde bulunmasını, kümelerin çakışmamasını ve okunan kayıtların inceleme durumunu kontrol eder. Oyun değerlerinin doğruluğunu, tüm sayfaların okunduğunu veya bütün dinamik durumların denendiğini kanıtlamaz.

## Yeni kayıt ve hata işlemi

1. Erişim koşullarını kontrol edin. İnceleme yapılan sayfanın kimliğini ve açıklayıcı adını reviewed_pages.json içine ekleyin. Yalnız gözlenen bilgileri ilgili bölümün analizine ve veri dosyasına yazın.
2. Sunucu erişimi reddederse kimliği ve sonucu access_failures.json ile ACCESS_LOG.md içine kaydedin. Engeli aşmaya çalışmayın. İncelenmemiş bir sayfayı okundu olarak işaretlemeyin.
3. Yeni hata kaydı site haritasında bulunmuyorsa build.py mevcut envanter birleşimine kendiliğinden eklemez. Bu durumda kaynak kimliğinin keşif kaydına da kanıta dayalı biçimde eklenmesi gerekir.
4. Yeni bilgiler için kaynak kimliğini, sürüm bağlamını, gözlem kapsamını ve belirsizliği yazın. Çelişen kaynakları ayrı kaydedin. Tasarım önerilerini kaynak bilgisiyle karıştırmayın.

## Kapsam sınırı

Site koşulları büyük ölçekli kazımayı ve geniş yeniden yayımlamayı sınırlar. Bu çalışma toplu içerik indirme döngüsü kurmaz. Site haritası, sayfalama ve dinamik içerikteki tüm olası durumları kanıtlamaz. Kaynak oyun istemcisinde bağımsız sınanmadı. İnceleme kapsamı için reviewed_pages.json ve erişim ayrıntıları için ACCESS_LOG.md esas alınır.

## Yerel arşivle devam

Kullanıcının sağladığı `tbhbilgileri_web/taskbarhero.org/tr` klasörü çevrimdışı kaynak olarak içe aktarıldı. Bu güncel aşamada yukarıdaki ağ erişimi uyarısı değişmedi: dışarıya yeni toplu istek göndermeyin. Arşivdeki 790 HTML sayfası `import_archive.py` ile ayrıştırılır. Betik 623 tekil Türkçe sayfayı başlık ve tablolarıyla kaydeder, 274 sitemap dışı rotayı envantere ekler ve 167 tekrarlı Drop Bulucu kopyasını tek tablo kümesinde özetler.

Yeniden üretim sırası: `python TaskbarHero_KnowledgeBase/99_Research_Logs/import_archive.py`, ardından `python TaskbarHero_KnowledgeBase/99_Research_Logs/build.py`, sonra `python TaskbarHero_KnowledgeBase/99_Research_Logs/check.py`. Çıktıların ana eşlemesi `22_Structured_Data/ARCHIVE_MANIFEST.csv`; sayaçları `ARCHIVE_SUMMARY.json` dosyasındadır. Bu aktarım sayfa tablolarını kapsar; dinamik oyun istemcisini veya her farklı dildeki içeriği doğruladığı anlamına gelmez.
