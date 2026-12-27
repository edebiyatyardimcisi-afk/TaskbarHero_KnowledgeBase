# Kapsam ve kaynak kayıtlarını okuma

## Kaynak kimlikleri

Kaynak kimlikleri bağlantı içermeyen metinlerdir. Örneğin tr~heroes/priest/ Türkçe kahraman sayfasını, en~monsters/ İngilizce düşman kategorisini belirtir. Ayırıcıdan önce dil, sonra kaynak yolu yer alır. site~ kimliği site düzeyindeki kayıtları belirtir. Kimlikler yerel dosya yolları değildir.

Bir profildeki kaynak kimliği, bilginin dayandığı sayfayı bulmak için kullanılır. Aynı kimliği SOURCES.md ve 22_Structured_Data içindeki envanterde arayabilirsiniz. Bir sayfanın yalnızca envanterde bulunması içeriğinin okunmuş olduğunu göstermez.

## Envanter alanları

22_Structured_Data içindeki url_inventory.csv keşfedilen kayıtları içerir. unreviewed_urls.csv içerik incelemesi tamamlanmamış alt kümeyi gösterir. Dosya adları eski URL terimini korur. Kayıtların içinde bağlantı yerine kaynak kimliği bulunur.

| Alan | Anlamı |
|---|---|
| source_id | Dil ve kaynak yolu kimliği |
| title | Okunan sayfanın başlığı veya açıklayıcı adı. Boşsa bilinmiyor |
| category | Kaynak yolundan sınıflandırılan kategori |
| parent | Yol yapısından çıkarılan üst kayıt |
| access | İçerik okundu, kontrol edilmedi veya kaydedilmiş erişim hatası |
| review | İçeriğin okunup okunmadığı |
| content_type | Kategori, ayrıntı veya site bilgisi gibi yol temelli sınıf |
| related_source_ids | Yol üzerinden çıkarılan ilişkili kayıt |
| relation_basis | İlişkinin nasıl belirlendiği |
| language | Kaynak dil kodu |
| in_sitemap | Kaydın site haritasında bulunup bulunmadığı |

Üst kayıt ve ilişkili kayıt alanları sayfa içindeki tüm çapraz bağlantıların doğrulandığı anlamına gelmez. Başlığı boş kayda tahmini başlık atanmaz. Erişim kontrol edilmedi durumundaki kayıtlar erişilemez sayılmaz.

## Kapsam ve erişim

27 Aralık 2026 yerel envanterinde 4.846 benzersiz kaynak kimliği, 58 içerik incelemesi ve 4.788 incelenmemiş kayıt bulunuyordu. İncelenmemiş kayıtlar içinde 403 yanıtı alınan üç boss ayrıntısı da vardır. Güncel sayılar için envanterdeki review ve access alanlarını sayın. Aynı sayfanın farklı dil sürümleri ayrı kayıt olarak yer alır.

İçeriği okundu durumu seçilmiş sayfanın incelendiğini gösterir. Sayfadaki bütün filtrelerin ve her dinamik durumun test edildiğini göstermez. Ayrıntılı erişim notları 99_Research_Logs içindeki ACCESS_LOG.md dosyasındadır. Web aracının açma hatası tek başına sunucunun erişimi reddettiğinin kanıtı değildir.

Kaynak resmi olmayan bir topluluk vikisidir. Oyun istemcisi üzerinde bağımsız doğrulama yapılmadı. Yama değişiklikleri sayısal değerleri etkileyebilir. Kaynakta bildirilen bilgi, bu bilgiden çıkarılan sonuç ve Noob Ways tasarım önerisi ayrı başlıklarda değerlendirilir.

## Araştırmayı sürdürme

1. Önce kullanım koşullarını ve erişim sınırlarını kontrol edin. Toplu kazıma için site sahibinin izni gerekir.
2. Öncelikli kaydı incelenmemiş listeden seçin. Erişim reddedilirse hatayı kaydedin ve engeli aşmaya çalışmayın.
3. Okunan içeriği özgün ifadelerle özetleyin. Kaynak kimliğini, inceleme tarihini ve belirsizlikleri kaydedin.
4. reviewed_pages.json ve gerekiyorsa access_failures.json kayıtlarını güncelleyin. Yerel üreticiyle indeksleri oluşturup check.py ile doğrulayın.

Yerel üretici internetten içerik indirmez. Sayfaların tamamının araştırıldığı iddia edilmez. Site haritası dışında kalan dinamik içeriklerin keşfi de tamamlanmış değildir.
