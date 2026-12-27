# Eşya kararları ve envanter güvenliği

## Doğrulanmış bilgiler

Küp rehberi saklanacak eşyaların toplu simya öncesinde kilitlenmesini önerir. Mekanikler sayfası Alt ve sol tıklamayı kilit işlemiyle ilişkilendirir. Simya eşyayı altın ve Küp deneyimi elde etmek için tüketir. Sentez aynı dereceden dokuz eşyayı tek çıktıya dönüştürür. Sökümde eşyanın kuşanılmamış olması gerekir ve kullanılan malzeme tüketilir.

Kutu açma, eşya kuşanma ve eşyayı tüketme ayrı işlemlerdir. İncelenen sayfalar otomatik kuşanmanın puanlama algoritmasını, otomatik satışın koşullarını ve dolu envanterdeki davranışı doğrulamıyor. Kilidin bütün işlemleri engellediği de doğrulanmadı.

## Karar akışından çıkarılan sonuç

1. Eşyanın kimliğini, yuvasını ve görünen özelliklerini incele. Kutu kaynağı tahmini varsa bunu kesin düşme oranı olarak yorumlama.
2. Kullanılacak veya ileride bir yapı için saklanacak eşyayı ayır. Kilit kullanılıyorsa işlem öncesi durumunu kontrol et.
3. Tüketimden önce eşyanın kuşanılmış olup olmadığını ve planlanan işlemin koşullarını doğrula.
4. Simya ile sentezi ayrı karşılaştır. Simya kaynak verirken sentez yeni bir eşya üretir. Sentezin daha yüksek dereceyi garanti etmediğini hesaba kat.
5. İşlem sonucunda harcanan girdiyi ve oluşan çıktıyı ayrı izle. Geri alma olanağı bu kaynaklarda doğrulanmadı.

## Noob Ways için tasarım önerisi

Yerel projede otomatik kuşanma ve satış zaten tanımlıdır. Kilit eklenirse satış, sentez ve otomatik seçim aynı koruma kuralını kullanmalı. Sentez önizlemesi tüketilecek üç eşyanın kimliğini göstermeli. Otomatik kuşanma önerisinde değişecek yuvayı ve mevcut eşyanın ne olacağını açıklamak yararlıdır.

Testte kilitli eşya, kuşanılmış eşya, dolu çanta ve eşit puanlı iki eşya ayrı senaryolar olmalı. Başarı ölçütü yanlış tüketim sayısı ve oyuncunun kararını geri çevirmek için harcadığı süredir. Bunlar tasarım önerileridir.

## Kaynak kayıtları

Taskbar Hero, cube; guide/cube-alchemy; mechanics; runes. Yerel Noob Ways, src/game/rules.js ve src/game/data.js.
