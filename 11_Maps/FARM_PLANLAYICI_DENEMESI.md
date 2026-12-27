# Farm planlayıcı denemesi

## Gözlem

Tarayıcıda sabit süre modelinden HP tabanlı modele geçildi. Referans aşama Vaha Yolu olarak seçildi. Süre 60 saniye, deneyim bonusu %100 ve altın bonusu %50 yapıldı. Normal zorluk ve altın sıralaması seçildiğinde sonuç sayısı 120'den 30'a düştü. Deneyim sıralamasına geçilip Vaha Yolu satırı kontrol edildi.

| Alan | Görünen değer |
|---|---:|
| Referans bölüm deneyimi | 74.376 |
| Referans bölüm altını | 9.084 |
| Tahmini süre | 60 saniye |
| Saatlik deneyim | 8.925.120 |
| Saatlik altın | 817.560 |
| Saatlik öldürme | 5.880 |

Bu satırda HP tabanlı ve sabit model referans bölümde aynı süreyi gösterdi. Sıfırla düğmesi modeli sabit süreye, referansı Otlak'a, zorluğu tümüne ve sıralamayı deneyime döndürdü.

## Hesap ve sınır

Deneyim hesabı 74.376 × 2 × 60, altın hesabı 9.084 × 1,5 × 60 ile uyuşur. Öldürme sayısı bölüm özetindeki 98 ile 60 çarpımına eşittir. Vaha Yolu dizilim toplamının 100 görünmesi ayrı bir kaynak uyuşmazlığıdır.

Bu deneme wiki aracının hesap davranışını gösterir. Gerçek oyun temizleme süresi ölçülmedi. Diğer bölümlerde HP ölçekleme formülünün tam biçimi ve güvenilir azami seviye alanının etkisi sınanmadı.

Kaynak kimliği tr~tools/farming/ .
