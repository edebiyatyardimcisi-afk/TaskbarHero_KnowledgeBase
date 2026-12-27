# Küp tabloları ve hesap sınırları

KUP_TABLOLARI.json, Küp ve Dereceler sayfalarında görülen sayısal tabloları yapılandırır. Oranlar yüzde birimindedir. Gösterilmeyen dereceler için sıfır varsayılmadı. Bazı satırların toplamı %100 değildir. Yuvarlama ve gösterim etkisinin payı doğrulanmadı.

## Alanlar

- `uretim` kayıtları üretim kademesini, gösterilen seviye aralığını ve derece dağılımını içerir. 5. ve 8. satırlarda kaynak yalnız tek seviye gösterir.
- `sentez` dokuz aynı dereceli eşyanın bir sonuca dönüşmesini açıklar. `ana` normal yükselişi, `ayni_yuzde` aynı derecede kalma değerini, `buyuk` iki derece yükselişi gösterir. Büyük başarı yüzdesinin diğer oranlara dahil edilme biçimi doğrulanmadı.
- `sentez_tarifleri` satırları sırasıyla tarif numarası, eşya seviyesi aralığı, gereken Küp seviyesi ve altın maliyetidir. İlk maliyet kaynakta çizgiyle gösterilir ve null tutulur.
- `sokum_maliyeti` satırları etki kademesi, süsleme, oyma ve yazıt altın maliyetidir. Ekipman kuşanılmamış olmalıdır.
- `dereceler` satırları derece, simya altını, Küp XP ve süsleme, oyma, yazıt yuvası sayılarıdır.
- `sunum` kayıtları jeton adı, altın ücreti ve gösterilen derece dağılımıdır. Jetonun kendisi de harcanır.

## Kaynak uyuşmazlığı

Dereceler sayfası sentez için dört yaklaşık oran gösterir. Küp sayfasının aynı girdiler için verdiği normal yükseliş ve büyük başarı oranları bunlarla uyuşmaz. Hesaplamada iki tablo birleştirilmemeli. Ayrıntılı Küp tablosu daha çok sonuç türü gösterir, fakat hangisinin güncel oyun davranışını yansıttığı oyun içinde doğrulanmadı.

Tariflerin seviye aralıkları sınırda çakışır. Aynı seviyeye birden fazla tarif uyduğunda seçim kuralı bilinmiyor. Olasılıkları doğrudan kesin sonuç garantisi olarak kullanmayın.

## Noob Ways için yorum

Üretim önizlemesinde kullanılan girdiler, tüketilecek altın ve olası sonuç dereceleri gösterilebilir. Başarı türleri birbirinden ayrılmadan beklenen değer hesaplamak hatalı sonuç üretebilir. Önce tasarımda birbirini dışlayan sonuçlar ve ağırlıkların toplamı tanımlanmalıdır.

Kaynak kimlikleri tr~cube/ ve tr~grades/ . İnceleme tarihi 27 Aralık 2026.
