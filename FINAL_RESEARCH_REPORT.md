# Araştırma raporu

Türkçe araştırma, kullanıcının sağladığı yerel HTTrack arşivindeki 790 HTML dosyasının çevrimdışı ayrıştırılmasıyla genişletildi. Her dosyada başlıklar, tablolar ve site içi bağlantılar işlendi; tekrar eden anlık görüntüler ayrı kaynak olarak tutuldu. Dışarıya toplu istek gönderilmedi. Türkçe arşivdeki 623 tekil rota tamamlandı.

| Ölçüt | Sayı |
|---|---:|
| Site haritalarında benzersiz URL | 4842 |
| Ek bağlantılar dahil keşfedilen URL | 5122 |
| İçeriği okunan URL | 638 |
| İncelenmeyen URL | 4484 |
| Türkçe incelenmemiş URL | 0 |
| Benzersiz rota yolu | 625 |
| Türkçe karşılığı olmayan tekil rota | 2 |
| İncelenmemiş tekil rota | 0 |
| Türkçe kaynak kimliği | 623 |
| Yerel arşiv HTML sayfası | 790 |
| Arşivde tekil Türkçe rota | 623 |
| Masaüstü başlangıç URL listesi | 623 |
| Başlangıç listesinin dışında bulunan arşiv rotası | 0 |
| Sitemap dışında bulunan arşiv rotası | 278 |
| Hash veya sorgu anlık görüntüsü | 167 |
| Kaynakta filtre panosu bulunan HTML dosyası | 176 |
| Arşivdeki filtre panosu örneği | 347 |
| Arşivdeki filtre seçim alanı | 859 |
| Seçilmiş wiki sayfalardaki çalışma zamanı filtre birleşimi | 950 |
| Seçilmiş wiki sayfalardaki çalışma zamanı sıralama seçeneği | 39 |
| Farm planlayıcısında canlı doğrulanan aşama | 120 |
| Tekil Drop Bulucu tablo kümesi | 1 |
| Tekil yerel iç bağlantı ilişkisi | 81866 |
| Arşiv aşama ayrıntısı | 120 |
| Arşiv canavar ayrıntısı | 61 |
| Arşiv yetenek ayrıntısı | 214 |
| Arşiv eşya ayrıntısı | 174 |
| Ekipman kategorisi | 20 |
| Ekipman nadirlik kayıt sayımı | 5760 |
| Adlandırılmış ekipman seviye satırı | 396 |
| Rün ağacı düğüm satırı | 197 |
| İncelenmemiş diğer dil URL'si (Türkçe rota okundu) | 4484 |
| Doğrulanmış erişim başarısızlığı | 3 |
| Markdown dosyası | 225 |
| JSON ve CSV dosyası | 77 |
| Bölüm veri dosyası | 66 |
| Kategori klasörü | 23 |
| Kahraman profili | 6 |
| Eşya ve malzeme profili | 3 |
| Kimlikle tekilleştirilmiş eşya örneği | 570 |
| Düşman profili | 6 |
| Bilinen kimlikle tekilleştirilmiş düşman | 61 |
| Bölüm verisindeki boss örneği | 4 |
| Yetenek notu | 7 |
| Kimlikle tekilleştirilmiş yetenek ayrıntısı | 214 |
| Yetenek ağacı düğümü | 11 |
| Bölüm verileriyle tekilleştirilmiş ağaç düğümü | 40 |
| Bölüm profili | 5 |
| Kodla tekilleştirilmiş bölüm örneği | 120 |
| Rün düğümü örneği | 6 |
| Evcil hayvan örneği | 3 |
| Evcil hayvan tablosu kaydı | 8 |
| Başarım tablosu kaydı | 56 |
| Mekanik notu | 11 |
| Rün ailesi örneği | 4 |
| Taş ve kırık örneği | 2 |
| Ödül örneği | 3 |

Boss listesinde 3 Act sonu adı bulunur. Ayrıntı savaş davranışları incelenmedi. Erişim başarısızlığı sayısı doğrulanmış site hatalarını ifade eder. Web aracının doğrudan açamadığı, bağlantıdan açılan örnekler günlükte kayıtlıdır.

Profil sayıları curated.json içindeki seçilmiş örnekleri gösterir. Tam Türkçe tablolar ayrıca arşiv JSON dosyalarında tutulur ve section_data.json içine alınır. Sitemap dışında bulunan Türkçe sayfalar envantere eklendi. 168 Drop Bulucu HTML kopyasının tablo içeriği aynı olduğu için tekrarlar tek veri kümesinde tutuldu.

## Eksik kalan araştırma

Türkçe arşivde 120 bölüm, 61 canavar, 214 yetenek, 174 eşya ayrıntısı, 20 ekipman kategorisi, 6 kahraman ve rün ağacı tablosu ayrıştırıldı. Ekipman kategorileri 5.760 nadirlik kaydı sayıyor. 396 adlandırılmış seviye ve kimlik var, ancak arşiv her nadirlik varyantının ayrı stat satırını vermiyor. Üç boss ayrıntı isteği daha önce HTTP 403 vermişti. Aynı sayfalar yalnız arşiv kopyalarından işlendi. İzole Chrome DevTools çalışma zamanında 10 tekil wiki sayfasındaki 13 tabloda toplam 950 filtre birleşimi ve 39 sıralama seçeneği; arama ve sıfırlama geçti. Farm planlayıcısında 120 satırlı hesap tablosunun formül ve filtre davranışları ile sıfırlaması geçti. 176 filtreli HTML dosyasının tüm durumları ayrı ayrı çalıştırılmadı. Otomatik kuşanma, yıldız ve kahraman shard kuralları kaynakta doğrulanmadı. Diğer dil kopyaları ile Steam istemcisinin davranışı çevrimdışı web arşivinden doğrulanamaz. 4.484 diğer dil URL'si ayrı ayrı okunmadı; bunların her biri Türkçe olarak okunmuş bir rota yoluyla eşleşiyor. Türkçe karşılığı olmayan iki tekil rota İngilizce içerikten incelendi.

## Noob Ways için öncelikler

1. Eşya kilidi ve sentez önizlemesiyle yanlış tüketimi azaltmak.
2. Otomatik kuşanma kararını rol ve stat farklarıyla açıklamak.
3. Farm hedeflerini ölçülen temizleme süresi üzerinden karşılaştırmak.
4. Seviye, yıldız ve rün katkılarını ayrı göstermek.
5. Prestij sıfırlamasını isteğe bağlı ve önizlemeli tutmak.

Öneriler tasarım notlarında (20_Design_Analysis/INDEX.md) ve yerel proje karşılaştırmasında (21_Noob_Ways_Integration/README.md) ayrıntılandırılır. Oyun dosyaları değiştirilmedi.

## İşlem durumu

Yerel üretim ve arşiv veri kontrolleri tamamlandı. Türkçe web arşivi işlendi; diğer diller ve oyun içi doğrulamalar kapsam dışında kaldığından bütün hedef tamamlandı olarak işaretlenmedi. Bu nedenle bilgisayarı kapatma komutu çalıştırılmadı.
