# Rün ağacını okuma

## Kaynakta görülen yapı

Rün tablosu düğüm kimliğini, adını, azami kademeyi ve önceki ya da sonraki düğümleri gösterir. İncelenen örnekte 1 numaralı Savaş Runu 10 ve 20 ile ilişkilidir. 10 numaralı Servet Runu üç kademeli görünür. 20 numaralı Büyüme Runu da üç kademelidir ve 21, 301 ve 401 yönlerine bağlantı gösterir.

21 ve 24 numaralı düğümlerin adları Komuta Runu olarak görünür. Aynı ad farklı kimliklerde kullanılabildiği için kayıtları adla birleştirmek bilgi kaybına yol açabilir. 22 numaralı Genişleme Runu üç kademeli görünür. Düğüm ayrıntıları yerel profillerde bulunur.

Kaynak kimliği tr~runes/ . Bağlantıların satın alma şartı olup olmadığı, çoklu ön koşulların nasıl değerlendirildiği ve her kademenin bedeli bu örneklerde doğrulanmadı.

## Tasarım çıkarımı

Kahraman yuvaları ve depolama gibi işlevsel açılımlar, salt sayısal güç artışından farklı kararlar doğurabilir. Oyuncu bir yuva açınca takım kompozisyonu değişebilir. Bir depolama artışı ise eşya yönetimi sıklığını etkileyebilir. Bu etkilerin büyüklüğü burada ölçülmedi.

## Noob Ways önerisi

Önizlemede mevcut kademe, sonraki kademenin etkisi, maliyet ve açık ön koşullar ayrı gösterilebilir. Düğüm kimliklerini kayıt anahtarı olarak kullanın. Birden çok ön koşul varsa hepsinin mi herhangi birinin mi gerektiğini veri modelinde açıkça belirtin. Bu model önerisi TBH uygulamasının doğrulanmış bir özelliği değildir.
