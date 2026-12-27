# Araştırma durumu

Türkçe arşivdeki 623 sayfa çevrimdışı işlendi. Site haritasındaki Türkçe URL'lerin tamamı arşivde bulundu; 0 Türkçe URL içerik incelemesi bekliyor. Diğer dil kopyaları ve oyun içi davranışlar aynı kapsamda doğrulanmadı.

- İncelenmeyen URL'ler (../22_Structured_Data/unreviewed_urls.csv)
- Tüm URL'ler (../22_Structured_Data/url_inventory.csv)
- Türkçe önceliklidir. İngilizce rehberler karşılaştırma için okundu.
- Tarayıcıda 10 tekil wiki sayfasında 13 tablo panosu, 950 filtre birleşimi, 39 sıralama seçeneği, arama ve sıfırlama denendi. Farm planlayıcısında 120 aşama için süre, HP modeli, bonus, filtre, sıralama ve sıfırlama davranışı çalıştırıldı. Tüm dinamik sayfa durumları tek tek denenmedi.
- Devam ederken önce site koşullarını kontrol edin. Toplu kazıma için site sahibinden izin alın. İzin yoksa sayfaları seçerek okuyun, yalnız doğrulanmış notları ekleyin.
- Yeni okunan sayfaları reviewed_pages.json dosyasına ekleyin, build.py içindeki ilgili profilleri güncelleyin ve yerel üreticiyi çalıştırın.
- Yerel arşiv eşlemesi ARCHIVE_MANIFEST.csv içindedir. 790 HTML sayfasını yeniden ayrıştırmak için import_archive.py çalıştırın.
