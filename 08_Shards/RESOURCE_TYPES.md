# Kırık, taş ve kahraman parçası ayrımı

## Doğrulanmış bilgiler

Obsidyen Kırığı, eşya kaydında süsleme malzemesi olarak sınıflandırılır. Silah için saldırı değeri örneği gösterilir. Soul Stone ise Act sonu bossuna girişle ilişkilendirilir ve başarılı temizlemede tüketilir. İncelenen kaynaklar bu iki malzemenin aynı kaynak ailesinde olduğunu göstermez. Kahraman shard'larının yıldız yükseltmesinde kullanıldığına ilişkin yeterli Taskbar Hero doğrulaması bulunmadı.

| Kayıt | Doğrulanan kullanım | Bilinmeyen |
|---|---|---|
| Obsidyen Kırığı | Süsleme malzemesi örneği | Kesin düşme olasılığı |
| Soul Stone | Act sonu bossuna giriş, başarılı temizlemede tüketim | Kesin düşme oranı |
| Kahraman parçası | İncelenen Taskbar Hero kaynaklarında doğrulanmadı | Edinim, tüketim ve yıldız ilişkisi |

## Tasarım açısından çıkarım

Adında kırık geçen bir malzemeyi kahraman parçası olarak yorumlamak kaynak hatasına yol açabilir. Envanterde kaynak türü ile kullanım hedefi ayrı tutulmalı. Bir malzeme eşya yuvasını değiştirirken başka bir kaynak savaş girişini veya kalıcı ilerlemeyi etkileyebilir.

## Noob Ways için tasarım önerisi

Yerel projede kahraman shard'ı ve Soul Stone ayrı alanlarda tutulur. Parça açıklamasında ilgili kahraman, yükseltme için gereken miktar ve eldeki miktar gösterilebilir. Boss giriş taşı için giriş ve tüketim anı açıkça yazılmalı. Başarısızlıkta tüketim kuralı yerel koddan ayrıca doğrulanmalı.

Kaynak edinimi ile kaynak harcaması ayrı olaylar olarak ölçülebilir. Böylece bir kahramanın açılmasını bekleme süresi ile boss girişinde biriken taş sayısı birbirine karışmaz. Bunlar önerilen ölçümlerdir.

## Kaynak kayıtları

Taskbar Hero, items/materials/111001-obsidian-shard ve stages. Yerel Noob Ways, src/game/data.js ve src/game/rules.js.
