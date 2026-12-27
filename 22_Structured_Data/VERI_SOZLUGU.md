# Yerel veri sözlüğü

## Dosyaların kapsamı

| Dosya | İçerik | Kullanım sınırı |
|---|---|---|
| curated.json | Seçilmiş kahraman, yetenek, düşman, eşya ve diğer örneklerin ortak özeti | Tüm oyun veritabanı değildir. Alanlar kayıt türüne göre değişir. |
| section_data.json | Bölümlerdeki yapılandırılmış veri dosyalarının bölüm yolu ile anahtarlanmış toplu görünümü | Anahtar bir yerel dosya yoludur. İçeriklerin güncelliğini ilgili bölüm dosyasıyla karşılaştırın. |
| url_inventory.csv | Keşfedilen kaynak kimlikleri, erişim ve inceleme durumu | Bir satır bir kaynak kimliğidir. İncelenmiş olmak oyun istemcisinde test edilmiş olmak anlamına gelmez. |
| unreviewed_urls.csv | İncelenmedi durumundaki envanter satırları | Erişimi reddedilmiş satırlar da incelenmediyse burada yer alır. |

## Kaynak kimlikleri

Envanterde `title` yalnız okunan sayfalarda doldurulur. `title_hint` okunmayan sayfanın yolundan çıkarılan başlık önerisidir. Sayfada görülen gerçek başlık olarak kullanılmamalıdır. `related_source_ids` alanındaki üst yol ilişkisi bağlantı içeriğinin doğrulandığını göstermez.

tr~heroes/ gibi bir kimlikte ayırıcıdan önce dil, sonra kaynak yolu bulunur. en~mechanics/ İngilizce sayfayı, site~ site kökünü veya site düzeyindeki dosyayı belirtir. Bunlar yerel kaynak anahtarlarıdır. Dil varyantlarını ve sondaki eğik çizgiyi karşılaştırırken koruyun.

Kaynak kimliği ile oyun içi kimlik ayrı alanlardır. Aynı kaynak birden çok örneği destekleyebilir. Örneğin rün düğümlerinin kimlikleri farklı olsa da kaynakları tr~runes/ olabilir. Kaynakta verilen bilgi ile araştırmacının çıkarımı veya tasarım önerisi aynı doğruluk düzeyinde değerlendirilmemelidir.

## curated.json alanları

| Alan veya grup | Anlamı |
|---|---|
| review_date | Özetin inceleme tarihi. |
| heroes | name kahraman adı, role rol, access erişim açıklaması, equipment_pair gösterilen ekipman çifti, level örnek seviye. stats içinde dps, attack, attack_speed, crit_percent, crit_damage_percent, hp, armor ve movement bulunur. |
| skills | name yetenek adı, hero kahraman adı, effect kısa etki açıklaması, id biliniyorsa yetenek kimliği. |
| skill_tree_nodes | hero kahraman, id ağaç düğümü, type tür, unlock_display gösterilen açılma değeri, max_rank azami kademe, effect_display gösterilen etki. Düğüm kimliği aktif yeteneğin kimliğiyle aynı değildir. |
| enemies | name ve id düşman, hp can, attack saldırı, attack_speed hız, movement hareket, range menzil, damage_type hasar türü, gold ve xp ödüller. Bölüm diziliminden çıkarılan kayıtlarda bu alanların bir kısmı bulunmayabilir. |
| bosses | name boss, stage bölüm etiketi, hp ve attack savaş değerleri, gold ve xp boss satırındaki ödüller, abilities doğrulanmışsa yetenek bilgisi. Bölüm ödülleriyle otomatik toplanmaz. |
| items | name eşya, id eşya kimliği, category kategori, rarity nadirlik. effect, level veya stats yalnız ilgili kayıtta bulunabilir. |
| stages | id bölüm kodu, name ad, difficulty zorluk, level bölüm seviyesi, waves dalga sayısı, gold ve xp bölüm özeti, boss boss adı. Bazı kayıtlarda boss_hp ve boss_attack bulunur. |
| runes ve rune_nodes | İlk grup ad, branch ve effect ile aile örneklerini verir. İkinci grup id, name, max_rank ve displayed_next ile seçili düğümleri verir. Gösterilen sonraki düğümler kesin satın alma ön koşulu sayılmaz. |
| pets | name hayvan, unlock_target hedef düşman, kills hedef adedi, online_only çevrimiçi koşulu, bonus açıklama ve displayed_value kaynakta gösterilen değer. Birim bilinmiyorsa değeri yüzdeye çevirmeyin. |
| shards | name, id ve type seçili kırık veya taş kaydını tanımlar. Kahraman parçası kullanımı bu alanlardan çıkarılamaz. |
| rewards | name ödül örneği, condition koşul veya bölüm değeri. |
| source | İlgili kaydın kaynak kimliği. İçerik düzeyinde ayrıntılı kanıt kapsamı için bölüm notlarını da okuyun. |

## section_data.json alanları

Üst düzey anahtarlar 01_General/VERI.json ve 04_Skills/YETENEK_VERI.json gibi yerel dosya adlarıdır. Değer, ilgili dosyanın kendi JSON nesnesi veya listesidir. Tüm bölümlere tek bir ortak satır şeması uygulanmaz.

| Alan grubu | Anlamı |
|---|---|
| kayit_turu, inceleme_tarihi, kaynak_kimligi ve kaynak_kimlikleri | Kayıt türü, inceleme zamanı ve kaynak anahtarları. Adlandırma bölüm dosyasına göre değişebilir. |
| kaynaklar | Bölüme göre kaynak kimlikleri listesi veya ayrıntılı kaynak kayıtları listesi olabilir. Türünü ilgili bölümde kontrol edin. |
| kimlik, id, dugum_kimligi, yetenek_kimligi | Kaydın kendi alanına özgü kimlikler. Düğüm ve aktif yetenek kimlikleri farklı ad uzaylarıdır. |
| secili_dugumler, yuva_maliyet_ornekleri | Rün düğümleri ve maliyet örnekleri. onceki_gosterim ve sonraki_gosterim kaynakta görünen yönleri korur. |
| islem_esikleri, ornek_sentez_tarifleri, ornek_sokum_maliyeti | Küp işlem eşikleri, seçili tarifler ve söküm maliyeti örnekleri. Tarif seviyesi ile Küp seviyesi ayrı alanlardır. |
| tbh ve noob_ways_yerel | Kaynak oyun ve yerel prototip verilerini ayırır. Yerel kural kaynak oyun için kanıt oluşturmaz. |
| belirsizlikler, bilinmeyenler, uyari ve not | Kapsam sınırları ve çelişkiler. Örneğin bazı yuva eşikleri farklı kaynaklarda uyuşmayabilir. |

## Envanter sütunları

| Sütun | Anlamı |
|---|---|
| source_id | Benzersiz yerel kaynak kimliği. |
| title | Okunmuş sayfa için kaydedilen başlık veya açıklayıcı ad. Boş alan başlığın bilinmediğini gösterir. |
| category | Kaynak yolundan türetilen kategori etiketi. |
| parent | Envanterde bulunan üst kaynak kimliği. Boşsa üst kayıt saptanmadı. |
| access | İçerik okundu, kontrol edilmedi veya HTTP 403 gibi gözlenen erişim durumu. |
| review | İçerik okundu veya incelenmedi. Erişim hatası inceleme sayılmaz. |
| content_type | Yol yapısına göre ayrılan detay, kategori veya araç ya da site bilgisi türü. |
| related_source_ids | Bu envanterde üst yol ilişkisini taşır. Sayfa içindeki gerçek çapraz bağlantıların tam listesi değildir. |
| relation_basis | İlişkinin nasıl çıkarıldığını açıklar. |
| route_key | Dil etiketi çıkarılmış kaynak yolu. Aynı yolun farklı dillerdeki içerikleri farklı olabilir. |
| reviewed_same_route | Aynı yolun içeriği okunmuş diğer dil kayıtları. Bu alan mevcut kaydın okunduğunu göstermez. |
| language | Dil etiketi. zh-tw gibi birleşik etiketleri tek alan olarak koruyun. |
| in_sitemap | Keşif sırasında site haritasında yer alıp almadığı. CSV içinde true ve false metindir. |

## Eksik değerler ve ilişkiler

JSON içinde null, değerin doğrulanmadığını veya ilgili örnekte bilinmediğini gösterir. Alanın hiç bulunmaması, kaydın o alanı taşımadığı anlamına gelir. false bilinen bir olumsuzluğu, 0 gerçek sıfırı belirtir. Boş liste, bağlama göre gösterilen öğe bulunmadığını anlatabilir ve bütün oyunda bulunmadığının kanıtı değildir. CSV boş alanları otomatik olarak sıfıra çevirmeyin.

Kimlikleri birleştirirken kayıt türünü de kullanın. Bir düşman kimliğiyle eşya kimliği aynı sayısal biçimde olsa bile aynı nesne değildir. Kahraman ilişkileri bazı kayıtlarda adla, bölüm ilişkileri etiket veya kodla tutulur. Kaynak anahtarı tek başına benzersiz oyun nesnesi anahtarı değildir. Ad değişikliklerinde eşleştirmeleri ayrıca denetleyin.

Gösterilen yüzde alanları ile hesapta kullanılan ondalık oranları ayırın. Örneğin curated.json içindeki crit_percent 2.5 değeri yüzde 2,5 anlamındadır. Saat, saniye ve seviye alanlarını dönüştürmeden önce alan adını ve bölüm açıklamasını kontrol edin.
