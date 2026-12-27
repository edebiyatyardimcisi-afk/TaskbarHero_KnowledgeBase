# Yeteneklerin takım içindeki görevi

## Doğrulanmış bilgi

Yetenek kayıtları saldırı sayısı, bekleme süresi ve sürekli etkinlik üzerinden sınıflandırılır. Kahraman ağacı aktif ve pasif düğümleri açılma eşikleriyle gösterir. Her etkinin aynı tetikleme türüne sahip olduğu sonucuna varılamaz.

| Yetenek | Kahraman | Bildirilen etki | İnceleme açısından önemli ayrım |
|---|---|---|---|
| Aegis Alanı | Şövalye | Yakındaki müttefikleri korumaya yönelik alan | Müttefiklerin alan içinde kalması önem taşıyabilir |
| Ok Yağmuru | Korucu | Geniş alana fiziksel hasar | Birden fazla hedefin konumu sonucu etkileyebilir |
| Ateş Topu | Büyücü | Çarpma noktasında ateş alan hasarı | Çarpma noktası ile düşmanların konumu ayrıdır |
| İyileştirme | Rahip | Müttefiki iyileştirme | Azami canın hangi birime ait olduğu doğrulanmadı |
| Şarj Tuzağı | Avcı | Tuzak etkisi | Tetikleme koşulu doğrulanmadı |
| Balta Dönüşü | Katil | Çevreye fiziksel hasar ve olası kanama | Doğrudan hasar ile kanama ayrı etkiler olabilir |
| Delici İtme | Şövalye | Saldırı sayısıyla etkinleşen fiziksel alan saldırısı | Saldırı hızı etkinleşme aralığını etkileyebilir |

Son sütundaki ifadeler etkilerden çıkarılan yorumlardır. Kesin menzil, süre, hedef sayısı ve etkinleşme kuralları her yetenek için doğrulanmış değildir.

## Ayrıntı kaydındaki uyuşmazlık

Delici İtme kaydının kimliği 10101 olarak gösterilir. Ayrıntıda menzil 200, ilk iki düzey değeri 2500 ve 2700 görünür. Bu değerlerin birimi açıkça doğrulanmadığından yüzde veya doğrudan hasar olarak çevrilmemelidir. Ağaçta azami düzey 5 görünürken ayrıntı tablosunda 10 düzey bulunur. Oyunda erişilebilir üst düzey bilinmiyor.

## Kaynaktan çıkarılan sonuç

Alan etkisi ile iyileştirme farklı ihtiyaçlara yanıt verir. Bir takımın başarısızlığına neden olan olay belirlenmeden yalnız hasar değerlerine göre seçim yapmak yanıltıcı olabilir. Örneğin yakın müttefikler erken düşüyorsa koruma alanının kapsamı ve iyileştirme hedefi araştırılmalıdır. Bu gözlem belirli bir takımın üstün olduğunu kanıtlamaz.

## Noob Ways için tasarım önerisi

Her düğümün açıklamasında tetikleme olayı, hedef, etki ve süre ayrı gösterilebilir. Oyuncu bir düğümü seçmeden önce hangi sorunu çözdüğünü anlayabilmelidir. Etki süresi veya tetikleme koşulu eksikse arayüz hesaplanmamış bir değer göstermemelidir. Testte yeteneğin kaç kez tetiklendiği ve hangi hedefleri etkilediği kaydedilebilir.

## Kaynak kayıtları

Yetenekler listesi, Delici İtme kaydı 10101, kahraman ağaçları. Yerel yapılandırılmış kayıt bölümü skills.
