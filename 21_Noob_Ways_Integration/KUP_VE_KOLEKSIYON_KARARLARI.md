# Küp ve koleksiyon için tasarım kararları

## Mevcut Noob Ways davranışı

Yerel `src/game/data.js` dosyasında sentez girdisi 3, eşya derecesi sayısı 5 ve envanter kapasitesi 60 olarak tanımlıdır. `src/game/rules.js` içindeki `synthesizeItems` aynı dereceden kuşanılmamış ilk üç eşyayı seçer ve bir üst dereceden eşya üretir. Ayrı üretim işlemi materyal karışımına göre sonuç derecesi seçer.

## Kaynak karşılaştırması

Taskbar Hero vikisi Küpte dokuz aynı dereceli girdiden tek sonuç ve yüksek derecelerde aynı derecede kalma olasılığı bildirir. Dereceler sayfasının yaklaşık sentez oranları Küp sayfasıyla uyuşmaz. Tam oyun içi olasılıklar doğrulanmadı. Ayrıntılar `15_Crafting/KUP_TABLOLARI.md` ve `KUP_TABLOLARI_ACIKLAMA.md` içindedir.

Eşyanın her adımda kesin yükseldiği varsayımsal bir modelde dört yükseltme için 3⁴ = 81 başlangıç eşyası gerekir. Dokuz girdili varsayımsal modelde 9⁴ = 6.561 gerekir. Bu karşılaştırma başarısızlıkları, farklı derecelerden gelen ganimeti ve ek üretim yollarını içermez. Gerçek ilerleme süresini göstermez.

## Noob Ways için öneri

Üçlü sentezi başlangıç değeri olarak koruyup işlem önizlemesini ölçün. Aynı envanterle önizlemede seçilen kimlikler ve sonuç derecesi gösterilmeli. Oyuncu vazgeçtiğinde eşya tüketilmemeli. Dokuzlu sentez denenecekse önce derece bazında elde etme ve tüketme hızlarını kaydedin. Aynı hedefe erişim süresi, dolu envanterde geçirilen süre ve yanlış tüketim sayısını karşılaştırın.

Vikide evcil hayvan pasiflerinin kozmetik seçimden bağımsız olduğu ve öldürme hedeflerinde yalnız çevrimiçi ilerlemenin sayıldığı belirtilir. Noob Ways için bu sistem henüz bir öneridir. Koleksiyon bonusları eklenirse yeni oyuncunun eski oyuncuyla güç farkını ve çevrimdışı ilerleme tercihine etkisini ölçün. İlk prototipte kozmetik seçimi güç hesabından ayrı tutun.

Kaynak kimlikleri tr~cube/, tr~grades/ ve tr~pets/ . Oyun kodu değiştirilmedi.
