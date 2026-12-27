"""Yerel, elle incelenmiş notlardan indeksleri ve profilleri üretir. Ağ erişimi yapmaz."""
import csv
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
LOG = ROOT / "99_Research_Logs"
DATE = "2026-12-27"


def source_id(url):
    parts = urlsplit(url).path.strip("/").split("/")
    languages = {"en", "ja", "ko", "zh", "zh-tw", "fr", "es", "pl", "tr", "ru", "uk", "th", "vi", "id"}
    language = parts.pop(0) if parts and parts[0] in languages else "site"
    return language + "~" + ("/".join(parts) + "/" if parts and parts != [""] else "")


def plain_text(text):
    def label(match):
        title, target = match.groups()
        reference = source_id(target) if target.startswith(("http:", "https:")) else target
        return title + " (" + reference + ")"
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", label, text)
    return re.sub(r"https?://[^\s)\]<>]+", lambda m: source_id(m[0]), text)


def write(path, text):
    path = ROOT / path
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix == ".md":
        text = plain_text(text)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def read_json(name):
    return json.loads((LOG / name).read_text(encoding="utf-8"))


def link(path):
    return "tr~" + path


def sources(paths):
    return "\n".join(f"- {link(p)}" for p in paths)


# Ad, rol, erişim, ekipman çifti, DPS, ATK, saldırı hızı, kritik %, kritik hasar %, HP, zırh, hareket,
# örnek yetenek, örnek etki, kaynak yolu
HEROES = [
    ("Şövalye", "Ön saf", "Ücretsiz başlangıç", "Kılıç ve kalkan", 1.82, 2, 0.9, 2.5, 140, 130, 45, 950, "Aegis Alanı", "Yakındaki müttefikleri korumaya yönelik alan etkisi.", "knight"),
    ("Korucu", "Menzilli fiziksel hasar", "Ücretsiz başlangıç", "Yay ve ok", 1.02, 1, 1, 4, 150, 60, 8, 850, "Ok Yağmuru", "Geniş alana fiziksel hasar uygular.", "ranger"),
    ("Büyücü", "Elementsel alan hasarı", "Ücretsiz başlangıç", "Asa ve küre", 1.14, 2, 0.55, 5, 165, 50, 5, 770, "Ateş Topu", "Çarpma noktasında ateş alan hasarı oluşturur.", "sorcerer"),
    ("Rahip", "İyileştirme ve destek", "Ücretsiz ek içerik, sayfada 500 coin ile açılma da belirtiliyor", "Asa ve ciltli kitap", 0.91, 1, 0.9, 2, 140, 95, 30, 700, "İyileştirme", "Bir müttefiki iyileştirir. Azami canın hangi birime ait olduğu doğrulanmadı.", "priest"),
    ("Avcı", "Tuzak ve menzilli hasar", "Ücretli ek içerik", "Arbalet ve cıvata", 1.43, 2, 0.7, 4.5, 155, 70, 15, 750, "Şarj Tuzağı", "Tuzak bırakır. Tetikleme koşulu doğrulanmadı.", "hunter"),
    ("Katil", "Yakın dövüş ve can çalma", "Ücretli ek içerik", "Balta ve küçük balta", 1.43, 2, 0.7, 2.5, 180, 115, 40, 850, "Balta Dönüşü", "Çevresine fiziksel hasar verir ve kanama uygulayabilir.", "slayer"),
]
ENEMIES = [
    ("Balçık", 10011, 50, 10, 0.4, 110, 200, "Fiziksel", 10, 10, "10011-slime"),
    ("Goblin Hırsızı", 10022, 45, 10, 1.1, 280, 170, "Fiziksel", 15, 15, "10022-goblin-thief"),
    ("Goblin Şamanı", 10023, 30, 18, 0.7, 135, 800, "Ateş", 20, 20, "10023-goblin-shaman"),
]
MATERIALS = [
    ("Küçük Yakut", 110001, "Sıradan", "110001-minor-ruby", "Silah için ateş hasarı, zırh için ateş direnci, aksesuar için saldırı değeri örnekleri gösterilir."),
    ("Obsidyen Kırığı", 111001, "Nadir olmayan", "111001-obsidian-shard", "Silah için saldırı değeri örneği verilir. Kaynak, olası kutuları aşama düzeyinden çıkarır."),
]
BOSSES = [("İskelet Kralı", "1-10"), ("Çölün Hükümdarı", "2-10"), ("Arkhon Morkar", "3-10")]
STAGES = [
    (1103, "Çorak Arazi", "1103-wasteland", 3, 11, 989, 788, "Ork", 65, 14),
    (1110, "Karanlık Tahtı", "1110-throne-of-darkness", 12, None, 3250, 1332, "İskelet Kralı", 1050, 50),
    (1210, "Firavun Bölgesi", "1210-pharaoh-s-underchannel", 22, None, 8500, 2808, "Çölün Hükümdarı", 1850, 80),
    (1310, "Cehennem Komuta Odası", "1310-hell-command-chamber", 32, None, 18750, 644, "Arkhon Morkar", 2550, 70),
]
BOSS_REWARDS = {"İskelet Kralı": (500, 36), "Çölün Hükümdarı": (500, 12), "Arkhon Morkar": (500, 1)}
STAGE_ENEMIES = [
    ("Ork", "ork", 65, 14, 15, 15, 1),
    ("Goblin", "goblin", None, None, None, None, 9),
    ("Yarasa", "yarasa", None, None, None, None, 9),
]
RUNE_NODES = [
    (1, "Savaş Runu", 1, [10, 20]),
    (10, "Servet Runu", 3, [11, 101, 201]),
    (20, "Büyüme Runu", 3, [21, 301, 401]),
    (21, "Komuta Runu", 1, [22, 25]),
    (22, "Genişleme Runu", 3, [23]),
    (24, "Komuta Runu", 1, []),
]
PETS = [
    ("Yarasa", "Yarasa", "Normal sandık ve deneyim bonusları", "100 ve 150"),
    ("Gözcü", "Dev Sinek", "Altın bonusu", "150"),
    ("Yanan İskelet", "Ateş Elementali", "Bölüm bossu sandığı bonusu", "100"),
]
TREE_NODES = [
    ("Rahip", "priest", 401003, "İyileştirme", "Aktif", 0, 5, "İyileştirme"),
    ("Rahip", "priest", 401013, "Cennetin Gazabı", "Aktif", 10, 5, "Cennetin Gazabı"),
    ("Rahip", "priest", 401021, "Bekleme Süresi Azaltma", "Pasif", 20, 10, "Bekleme süresi azaltma +20"),
    ("Rahip", "priest", 401022, "İyileşme Geliştirme", "Pasif", 20, 10, "Yetenek iyileştirmesi +70"),
    ("Rahip", "priest", 401043, "Diriliş", "Aktif", 40, 5, "Diriliş"),
    ("Rahip", "priest", 401052, "Tüm Elementel Direnç Geliştirme", "Pasif", 50, 10, "Tüm element dirençleri +20"),
    ("Avcı", "hunter", 501013, "Hızlı Yükleyici", "Aktif", 10, 5, "Hızlı Yükleyici"),
    ("Avcı", "hunter", 501023, "Şarj Tuzağı", "Aktif", 20, 5, "Şarj Tuzağı"),
    ("Avcı", "hunter", 501022, "Soğuk Hasarı Geliştirme", "Pasif", 20, 10, "Soğuk hasar yüzdesi +150"),
    ("Avcı", "hunter", 501033, "Arbalet Kulesi", "Aktif", 30, 5, "Arbalet Kulesi"),
    ("Avcı", "hunter", 501071, "Saldırı Hızı Güçlendirme", "Pasif", 70, 10, "Saldırı hızı +40"),
]
RUNES = [
    ("Komuta Runu", "Dizilim", "İkinci ve üçüncü kahraman yuvalarını açan düğümlerle ilişkilidir."),
    ("Servet Runu", "Ekonomi", "Altın üretimi dalında örneklenir."),
    ("Büyüme Runu", "Deneyim", "Öldürme başına deneyim dalında örneklenir."),
    ("Genişleme Runu", "Depolama", "Envanter kapasitesi dalında örneklenir."),
]
REWARDS = [
    ("Bölüm 1-1 ilk temizleme başarımı", "İlk 1-1 temizlemesi", "achievements/"),
    ("İlk sentez başarımı", "İlk Nadir olmayan eşya sentezi", "achievements/"),
    ("Otlak bölüm ödülü", "Normal 1-1 için 140 altın ve 155 EXP", "stages/1101-pasture/"),
]
ROLE_NOTES = {
    "knight": "Yüksek can ve zırh ön saf için avantajdır. Alan koruması, kırılgan hasar rollerine yardımcı olabilir. Tek başına hasar verimi ayrıca ölçülmelidir.",
    "ranger": "Menzilli hasar ve hız, ön saf korumasıyla birlikte değerlendirilebilir. Savunma değerleri düşük olduğundan odaklanılan hasara duyarlılık beklenir.",
    "sorcerer": "Alan etkisi kalabalık dalgalarda değer kazanabilir. Düşük can nedeniyle Şövalye ve Rahip ile birlikte kullanımı sınanabilir.",
    "priest": "İyileştirme ve güçlendirme takımın sürekliliğine katkı sağlayabilir. Doğrudan hasar katkısı düşükse kısa savaşlarda fırsat maliyeti oluşabilir.",
    "hunter": "Tuzak ve menzilli etkiler farklı hasar kaynakları sağlar. Tuzak tetiklenmesinin güvenilirliği karşılaşmaya bağlı olabilir.",
    "slayer": "Can tüketen güçlenme ile can çalma arasında risk yönetimi doğabilir. İyileştirme desteğiyle birlikte performansı ölçülebilir.",
}

CATEGORIES = {
    "01_General": ("Genel oyun bilgileri", ["", "guide/", "guide/first-hour/"], """
TBH, görev çubuğuna sabitlenebilen küçük bir pencerede çalışan idle ARPG olarak tanıtılır. En çok üç kahraman dalgalarla otomatik savaşır. Oyuncu takımını, gelişimini ve kaynak kullanımını yönetir.

Ana döngü savaş, altın ve deneyim kazanımı, ekipman ya da kutu edinimi, geliştirme ve daha ileri aşamaya geçişten oluşur. Başlangıç rehberi erken aşamada sistem açılımlarına öncelik verir. Bu öneri rehber yazarının stratejisidir.
"""),
    "02_Heroes": ("Kahramanlar", ["heroes/"], """
Altı kahraman için ayrı profil bulunur. İstatistikler ekipmansız seviye 1 değerleridir. En fazla üç kahraman sahaya çıkar. Sayfa, ilk üç sınıfı başlangıç seçimi, Rahip'i ücretsiz DLC, Avcı ve Katil'i ücretli DLC olarak ayırır.
"""),
    "03_Classes": ("Sınıflar ve roller", ["heroes/", "tier-list/"], """
Şövalye ön safta dayanıklılık, Korucu menzilli fiziksel hasar, Büyücü elementsel alan hasarı sağlar. Rahip iyileştirme ve güçlendirme, Avcı tuzaklar, Katil yakın dövüşte can çalma çevresinde tanımlanır. Bunlar wiki sınıflandırmalarıdır.

Tier listesi Haziran 2026 topluluk görüşünü yansıtır. Takım önerileri bağlama ve yamaya bağlıdır.
"""),
    "04_Skills": ("Yetenekler", ["skills/", "heroes/"], """
Wiki 106 aktif veya saldırı kaydı ile 108 pasif kaydı ayırır. Bunların tümü kahramanlara ait değildir. Kahraman sayfaları aktif yetenekleri ve pasif düğümleri açılma eşikleriyle gösterir. Aktivasyon saldırı sayısına, bekleme süresine veya sürekli etkiye bağlı olabilir.

Delici İtme ayrıntısı 1–10 düzeyi için değer gösterirken Şövalye ağacında ilgili düğümün azami seviyesi 5 görünür. Bu farkın uygulanabilir oyun seviyesi üzerindeki etkisi doğrulanmadı.
"""),
    "05_Items": ("Eşyalar", ["items/", "grades/"], """
Wiki 20 ekipman türü ve 10 nadirlik kademesi bildirir. Türler silah, ikincil eşya, zırh ve aksesuar gruplarına ayrılır. Nadirlik, simya getirisi, Küp deneyimi ve yuva kapasitesiyle ilişkilidir.

Malzeme örnekleri ayrı profillerdedir. 5.760 ekipman kaydının tamamı indirilmedi. Seviye dizilerinin toplu kopyası yerine kategori bağlantıları kullanılır.
"""),
    "06_Inventory": ("Envanter ve eşya yönetimi", ["cube/", "runes/", "guide/cube-alchemy/"], """
Küp rehberi toplu simya öncesi saklanacak eşyaların kilitlenmesini önerir. Mekanikler sayfası Alt + sol tıklamayı eşya kilidi olarak açıklar. Rün rehberi envanter kapasitesi, kasa sayfaları ve otomatik kutu açma için düğüm aileleri belirtir.

Otomatik kuşanma, eşya puanlama formülü, otomatik satış ve manuel karşılaştırma kuralları incelenen sayfalarda doğrulanmadı. Otomatik kutu açma ile otomatik kuşanma farklı işlemlerdir.
"""),
    "07_Runes": ("Rünler", ["runes/"], """
Rün ağacı kahraman seviye 3'te açılan hesap geneli pasif gelişim olarak anlatılır. Wiki 197 düğüm ve 195 bağlantı bildirir. Dizilim, ekonomi, deneyim, depolama, sandık, savaş, çevrimdışı ilerleme ve Küp dalları örneklenir.

İkinci ve üçüncü takım yuvaları Komuta rünleriyle açılır. Ağaç sıfırlanabilir olarak tanımlanır. Kesin sıfırlama maliyeti doğrulanmadı.
"""),
    "08_Shards": ("Kırıklar ve taşlar", ["items/materials/111001-obsidian-shard/", "stages/"], """
Obsidyen Kırığı wiki tarafından bir süsleme malzemesi olarak sınıflandırılır. Adında kırık geçmesi, kahraman yıldızı yükseltmek için kullanıldığını göstermez. Soul Stone ise bölüm rehberinde Act boss erişimiyle ilişkilendirilir ve başarılı temizlemede tüketilir.

Kahraman shard ekonomisi veya yıldız sistemi için bu kaynaklarda yeterli açıklama bulunmadı.
"""),
    "09_Enemies": ("Düşmanlar", ["monsters/"], """
Balçık, Goblin Hırsızı ve Goblin Şamanı için üç ayrıntı incelendi. HP, saldırı, hız, menzil, hasar türü ve temel ödüller profil dosyalarındadır. Aynı düşman bazı bölümlerde boss, başka bölümlerde normal düşman olarak işaretlenebilir.
"""),
    "10_Bosses": ("Bosslar", ["stages/", "monsters/10022-goblin-thief/"], """
Normal zorlukta Act sonu örnekleri 1-10 İskelet Kralı, 2-10 Çölün Hükümdarı ve 3-10 Arkhon Morkar olarak listelenir. 1-1 içinde Goblin Hırsızı da boss rolünde görünür. Bu iki boss kullanımı ayrılmalıdır.

Act boss denemelerinde Soul Stone yalnız başarılı temizlemede tüketilir. Ayrıntılı fazlar ve özel saldırılar doğrulanmadı.
"""),
    "11_Maps": ("Bölümler ve bölgeler", ["stages/", "stages/1101-pasture/"], """
Kampanya üç Act, on bölüm ve dört zorlukla toplam 120 aşama olarak verilir. Normal, Kabus, Cehennem ve Azap düzey aralıkları sırasıyla 1–32, 33–52, 53–77 ve 78–95 olarak gösterilir.

1-1 Otlak için örnek bölüm sayfası 10 dalga, 140 altın ve 155 EXP bildirir. Aynı sayfada 5 Balçık, 5 Goblin ve bir boss listelenmesi, özetin 10 öldürme değeriyle uyuşmaz. Bu sayıların ilişkisi açıklanmıyor.
"""),
    "12_Combat": ("Savaş", ["mechanics/", "skills/"], """
Wiki stat hesabında sabit, toplamsal ve çarpımsal katkıları ayırır. Kritik şansı ve saldırı hızı üst sınırı olmayan, direnç ve bekleme azaltma gibi değerler sınırlı özellikler olarak tanımlanır.

Hasar azaltma sırası kaçınma, blok, direnç, zırh, hasar azaltma ve sabit emilimi içerir. Sonuç için en az 1 hasar tabanı belirtilir. Hedef seçimi ve kesin zırh eğrisi açıklanmadığı için yeniden kurulmadı.
"""),
    "13_Progression": ("İlerleme", ["mechanics/", "runes/", "heroes/"], """
Mekanikler sayfası azami kahraman seviyesini 100, azami seviyeye toplam XP'yi 1.997.771.834 olarak verir. Seviye farkı 6 veya daha fazla olduğunda XP cezasından söz edilir. Çevrimdışı kazanç altın ve XP ile sınırlı, üst sınır 8 saat olarak bildirilir.

Rün ağacında çevrimdışı ödülü açan ve artıran düğümler vardır. Aynı mekanikler sayfası prestij olmadığını belirtir. Yıldız, günlük ve haftalık ödüller için doğrulanmış kural bulunmadı.
"""),
    "14_Economy": ("Ekonomi", ["cube/", "runes/", "tools/farming/", "market/"], """
Altın savaş ve simya ile ilişkilendirilir. Rünler altın üretimi ve simya getirisi üzerinde etkili olabilir. Harcama kararı, ekipmanı koruma, dönüştürme veya sentezleme arasında yapılır.

Farm planlayıcı saatlik altın, XP ve öldürme hedeflerini ayırır. Bu hedeflerin sıralaması takımın temizleme süresine bağlıdır. Steam pazarı harici bir sistemdir ve sayfanın yama bilgisi güncel durum garantisi vermez.
"""),
    "15_Crafting": ("Üretim", ["cube/", "guide/cube-alchemy/"], """
Küp, kahraman seviye 4'te açılır. Başlangıçta simya ve sentez bulunur. Sentez aynı dereceden dokuz eşyayı tek çıktıya dönüştürür. Çıktı seviyesi bir seçim alanından alınır. Küp seviye 5'te rastgele ekipman veya aksesuar üretimi açılır.

İlk kademelerde yükselme ağırlıklı olan sentez, yüksek kademelerde aynı derecede kalma veya nadiren iki derece atlama olasılığı içerir. Kesin oranlar yama duyarlıdır.
"""),
    "16_Upgrades": ("Ekipman geliştirme", ["cube/", "grades/", "items/"], """
Küp seviyesi 8'de Decoration, 10'da Removal, 15'te Engraving, 25'te Inscription açıldığı belirtilir. Decoration tek statlı malzeme, Engraving iki statlı canavar malzemesi, Inscription rastgele statlı parşömen ile ilişkilendirilir. Küp sayfası oymayı Ölümsüz ve üzeri ile sınırlar. Derece tablosunda Nadir için de oyma yuvası gösterildiğinden bu uygunluk çelişkilidir.

Söküm için eşyanın kuşanılmamış olması gerekir. Rehber sökülen malzemenin kaybolduğunu ve altın ücreti olduğunu belirtir. Yuvalar nadirlik kademesine bağlıdır.
"""),
    "17_UI_UX": ("Arayüz ve kullanıcı deneyimi", ["", "cube/", "tools/farming/", "tools/drops/"], """
Oyunun küçük görev çubuğu penceresiyle sunulduğu ana sayfada belirtilir. Küpte seviye seçimi ve kilit kısayolu örnekleri bulunur. Oyunun tüm HUD yerleşimi, görsel hiyerarşisi ve mağaza ekranı doğrudan gözlemlenmedi.

Wiki araçlarının arama, sıralama ve filtreleri oyun arayüzü kanıtı değildir. Seçilmiş wiki tablolarının filtreleri ve farm planlayıcısı izole Chrome çalışma zamanında denendi.
"""),
    "18_Rewards": ("Ödüller", ["achievements/", "stages/", "tools/drops/"], """
Wiki 56 Steam başarımı bildirir. Başarımlar seviye, bölüm temizleme, üretim ve toplam öldürme gibi farklı hedeflere bağlanır. Başarım yüzdeleri zamana bağlıdır.

Kutu bulucu olası kaynakları seviyeden ve kutu ailesinden çıkarır. Tam eşya ganimet tablosu bulunmadığı için listelenen kutu içeriği, düşman başına kesin düşme ihtimali olarak yorumlanamaz.
"""),
    "19_Game_Mechanics": ("Oyun mekanikleri", ["mechanics/", "cube/", "runes/", "stages/", "tools/drops/"], """
Savaş ve gelişim arasındaki ilişki için aşağıdaki mekanik notlarına bakın. Bunlar wiki anlatımına dayanır. Oyun istemcisinde bağımsız test yapılmadı.
"""),
    "20_Design_Analysis": ("Tasarım analizi", ["cube/", "runes/", "mechanics/", "tools/farming/"], """
Bu bölüm tasarım yorumudur. Kaynakta bildirilen özellikleri kopyalama önerisi olarak değerlendirmeyin.

| Sistem | Oyuncuya katkı | Risk | Uygulama zorluğu |
|---|---|---|---|
| Otomatik savaş | Takımı izlerken karar verme | Pasiflik ve okunmayan sonuçlar | Orta |
| Rün ağacı | Uzun vadeli seçimler | Tek baskın rota | Orta |
| Sentez | Fazla eşyaya kullanım | Yanlış tüketim | Düşük |
| Kademeli üretim | Yeni hedefler | Menü yükü ve rastgelelik | Orta |
| Çevrimdışı ödül | Ara verme özgürlüğü | İlerleme dengesinin bozulması | Orta |

Öncelik, güvenli eşya işlemleri ve anlaşılır savaş geri bildirimidir. Başarıyı süre yerine anlamlı karar sayısı, yanlış tüketim ve aşama başarısı ile izlemek önerilir.
"""),
    "21_Noob_Ways_Integration": ("Noob Ways uyarlama önerileri", [], """
Yerel proje incelemesi C:\\Users\\amilc\\Desktop\\three-js\\noobs-ways\\docs\\GDD.md, C:\\Users\\amilc\\Desktop\\three-js\\noobs-ways\\src\\game\\data.js ve C:\\Users\\amilc\\Desktop\\three-js\\noobs-ways\\src\\game\\rules.js dosyalarına dayanır. Proje dört sınıf, üç takım yuvası, beş eşya derecesi, üçlü sentez, kahraman shard'ı, rünler ve prestij tanımlar. Bunlar TBH doğrulaması değildir.

| Öncelik | Öneri | Gerekçe ve ölçüm |
|---|---|---|
| 1 | Eşya kilidi ve toplu işlem önizlemesini değerlendir | Yanlış tüketilen değerli eşya sayısını izle. |
| 2 | Otomatik kuşanma kararını rol bazında açıkla | Sadece toplam puanın destek rolünü bozup bozmadığını test et. |
| 3 | Farm hedeflerini altın, XP ve materyal olarak ayır | Aynı takımın ölçülen temizleme süreleriyle karşılaştır. |
| 4 | Rün ve yıldız katkılarını ayrı göster | Oyuncunun güç artışının kaynağını anlayıp anlamadığını ölç. |
| 5 | Prestiji isteğe bağlı, önizlemeli tut | Sıfırlanacak ve korunacak değerleri listele. |

Prototipte autoEquipBest ve autoSell zaten vardır. Ücretsiz veya premium kararını bu araştırma değiştirmez. Öneriler yalnız dokümantasyondur, oyun koduna uygulanmadı.
"""),
    "22_Structured_Data": ("Yapılandırılmış veri", [], """
curated.json yalnız incelenen örnekleri içerir. URL envanteri ayrı CSV dosyasındadır. Bilinmeyen alanlar null olarak tutulur. Sayılar wiki verisidir ve oyun içinde doğrulanmamıştır.
"""),
}


CATEGORIES["23_Pets"] = ("Evcil hayvanlar", ["pets/"], "Evcil hayvan sayfası açılma hedeflerini ve kalıcı pasifleri gösterir. Üç örnek ayrı profillerde işlenmiştir. Bazı hayvanlar için ek içerik koşulları bulunur. Sayfa, öldürmeyle açılan hayvanlarda çevrimdışı öldürmelerin sayılmadığını bildirir.")


def profile(path, name, category, url, body):
    write(path, f"# {name}\n\n## Genel bilgiler\n\n- Kategori: {category}\n- Kaynak kimliği: {url}\n- İnceleme tarihi: {DATE}\n\n## Doğrulanmış bilgi\n\n{body}\n\n## Kaynaklar\n\n- {url}")


def cube_tables():
    data = json.loads((ROOT / "15_Crafting/KUP_TABLOLARI.json").read_text(encoding="utf-8"))

    def table(headers, rows):
        return "\n".join("| " + " | ".join(str(v) if v is not None else "—" for v in row) + " |"
                         for row in [headers, ["---"] * len(headers), *rows])

    def rates(values):
        return ", ".join(f"{name} %{value}" for name, value in values.items())

    sections = [
        ("Dereceler", ["Derece", "Simya altını", "Küp XP", "Süsleme", "Oyma", "Yazıt"], data["dereceler"]),
        ("Üretim", ["Kademe", "Seviye", "Dağılım"], [(r["tier"], r["seviye"], rates(r["yuzdeler"])) for r in data["uretim"]]),
        ("Sentez", ["Girdi", "Aynı %", "Sonuç", "Sonuç %", "Büyük başarı", "Büyük başarı %"],
         [(r["girdi"], r.get("ayni_yuzde"), r["ana"], r["ana_yuzde"], r.get("buyuk"), r.get("buyuk_yuzde")) for r in data["sentez"]]),
        ("Sentez tarifleri", ["Tarif", "Seviye", "Küp seviyesi", "Altın"], data["sentez_tarifleri"]),
        ("Söküm", ["Etki kademesi", "Süsleme", "Oyma", "Yazıt"], data["sokum_maliyeti"]),
        ("Sunum", ["Jeton", "Altın", "Dağılım"], [(r["jeton"], r["altin"], rates(r["yuzdeler"])) for r in data["sunum"]]),
    ]
    write("15_Crafting/KUP_TABLOLARI.md", "# Küp sayısal tabloları\n\n" +
          "\n\n".join(f"## {title}\n\n{table(headers, rows)}" for title, headers, rows in sections) +
          "\n\nOranların sınırları ve kaynak uyuşmazlığı KUP_TABLOLARI_ACIKLAMA.md dosyasındadır.\n\nKaynak kimlikleri tr~cube/ ve tr~grades/ .")


def main():
    cube_tables()
    reviewed = read_json("reviewed_pages.json")
    urls = read_json("sitemap_urls.json")
    for folder, (title, refs, body) in CATEGORIES.items():
        tail = "\n\n## Kaynaklar\n\n" + sources(refs) if refs else ""
        write(f"{folder}/README.md", f"# {title}\n\n{body.strip()}{tail}")
    heroes = []
    skills = []
    for i, h in enumerate(HEROES, 1):
        name, role, access, gear, dps, atk, speed, crit, critd, hp, armor, move, skill, effect, slug = h
        url = link(f"heroes/{slug}/")
        stats = dict(dps=dps, attack=atk, attack_speed=speed, crit_percent=crit, crit_damage_percent=critd, hp=hp, armor=armor, movement=move)
        heroes.append(dict(name=name, role=role, access=access, equipment_pair=gear, stats=stats, source=url, level=1))
        skills.append(dict(name=skill, hero=name, effect=effect, id=10101 if i == 1 else None, source=link("skills/active/10101-piercing-thrust/") if i == 1 else link("skills/")))
        # Şövalye örnek becerisi Aegis'tir, ayrıntısı incelenen Delici İtme ayrı kayıttır.
        if i == 1:
            skills[-1]["id"] = None
            skills[-1]["source"] = link("skills/")
        body = f"Rol {role}. Erişim {access}. Ekipman çifti {gear}.\n\n| Ölçüt | Seviye 1 |\n|---|---:|\n| DPS | {dps} |\n| ATK | {atk} |\n| Saldırı hızı | {speed} |\n| Kritik | %{crit} |\n| Kritik hasar | %{critd} |\n| HP | {hp} |\n| Zırh | {armor} |\n| Hareket | {move} |\n\n## Örnek yetenek\n\n{skill} — {effect}\n\nYıldız sistemi ve tam gelişim eğrisi doğrulanmadı."
        profile(f"02_Heroes/hero_{i:03}_{slug}.md", name, "Kahraman", url, body + f"\n\nYetenek etkisi için yetenek dizini ({link('skills/')}) kullanıldı.\n\n## Tasarım yorumu\n\n{ROLE_NOTES[slug]} Bu değerlendirme oynanış testiyle doğrulanmadı.")
        profile(f"03_Classes/class_{slug}.md", name, "Sınıf", url, f"Rol {role}. Ekipman çifti {gear}. Erişim {access}.\n\nÖrnek yetenek {skill}. {effect}\n\n## Tasarım yorumu\n\nRol karşılaştırmasında temel DPS tek başına yeterli değildir. Koruma ve iyileştirme katkıları ayrı ölçülmelidir.")
    skills.append(dict(name="Delici İtme", hero="Şövalye", id=10101, effect="Fiziksel alan saldırısı; saldırı sayısıyla etkinleşir.", source=link("skills/active/10101-piercing-thrust/")))
    for i, s in enumerate(skills, 1):
        body = f"Kahraman {s['hero']}. {s['effect']} Kaynak kimliği {s['id'] if s['id'] else 'doğrulanmadı'}."
        if s["id"] == 10101:
            body += "\n\nAyrıntı sayfası menzili 200, seviye 1 değerini 2500 ve seviye 2 değerini 2700 olarak gösterir. Ağaçtaki azami seviye 5 ile ayrıntı tablosundaki 10 düzey arasındaki fark açıklanmıyor."
        profile(f"04_Skills/skill_{i:03}.md", s["name"], "Yetenek", s["source"], body)
    tree_nodes = []
    for hero, slug, ident, name, kind, unlock, rank, effect in TREE_NODES:
        source = link(f"heroes/{slug}/")
        tree_nodes.append(dict(hero=hero, id=ident, name=name, type=kind, unlock_display=unlock, max_rank=rank, effect_display=effect, source=source))
        profile(f"04_Skills/tree_{ident}.md", name, "Yetenek ağacı düğümü", source, f"Kahraman {hero}. Düğüm kimliği {ident}. Tür {kind}. Ağaçta açılma değeri {unlock}, azami seviye {rank} olarak gösterilir.\n\nGösterilen etki {effect}. Sayısal pasif değerlerin kademe başına mı toplam mı olduğu doğrulanmadı. Düğüm kimliği, etkin yeteneğin ayrı kimliğiyle karıştırılmamalıdır.")
    enemies = []
    for name, ident, hp, atk, speed, move, reach, element, gold, xp, slug in ENEMIES:
        url = link(f"monsters/{slug}/")
        enemies.append(dict(name=name, id=ident, hp=hp, attack=atk, attack_speed=speed, movement=move, range=reach, damage_type=element, gold=gold, xp=xp, source=url))
        profile(f"09_Enemies/enemy_{ident}.md", name, "Düşman", url, f"ID {ident}. HP {hp}, ATK {atk}, saldırı hızı {speed}, hareket {move}, menzil {reach}. Hasar türü {element}. Ödül {gold} altın ve {xp} EXP.\n\nDirenç, davranış ve özel yetenek ayrıntıları doğrulanmadı.")
    for name, slug, hp, atk, gold, xp, count in STAGE_ENEMIES:
        source = link("stages/1103-wasteland/")
        enemies.append(dict(name=name, id=None, hp=hp, attack=atk, gold=gold, xp=xp, lineup_count=count, stage=1103, source=source))
        stats = f"Can {hp}, saldırı {atk}, altın {gold}, deneyim {xp}." if hp is not None else "Tekil istatistikler bu bölüm kaydında doğrulanmadı."
        profile(f"09_Enemies/stage1103_{slug}.md", name, "Bölümde görülen düşman", source, f"Normal 1-3 diziliminde {count} adet gösterilir. {stats}\n\nDizilim toplamı ile bölüm özetindeki öldürme sayısı uyuşmadığından bu sayı gerçek dalga üretim garantisi olarak yorumlanmamalıdır. Özel saldırılar ve dirençler doğrulanmadı.")
    items = []
    for name, ident, rarity, slug, effect in MATERIALS:
        url = link(f"items/materials/{slug}/")
        items.append(dict(name=name, id=ident, category="Süsleme malzemesi", rarity=rarity, effect=effect, source=url))
        profile(f"05_Items/Materials/material_{ident}.md", name, "Malzeme", url, f"ID {ident}. Nadirlik {rarity}. {effect}\n\nKutu kaynakları wiki tarafından çıkarılır. Kesin düşme oranı doğrulanmadı.")
    armor_url = link("items/gear/armor/")
    items.append(dict(name="Ahşap Zırh", id=510001, category="Zırh", rarity=None, level=1, stats=None, source=armor_url))
    profile("05_Items/Armor/armor_510001.md", "Ahşap Zırh", "Zırh", armor_url, "Kategori ilerleme tablosunda ID 510001 ve seviye 1 ile görünür. Tekil eşyanın temel statları ve düşme kaynağı doğrulanmadı.")
    bosses = []
    for name, stage in BOSSES:
        ident, _, slug, _, _, _, _, _, hp, atk = next(s for s in STAGES if s[7] == name)
        url = link(f"stages/{slug}/")
        gold, xp = BOSS_REWARDS[name]
        bosses.append(dict(name=name, stage=stage, hp=hp, attack=atk, gold=gold, xp=xp, abilities=None, source=url))
        profile(f"10_Bosses/act_{stage[0]}_boss.md", name, "Act bossu", url, f"Normal {stage} bölüm diziliminde can {hp}, saldırı {atk} olarak gösterilir. Boss satırında {gold} altın ve {xp} deneyim yer alır. Bölüm ödülüyle bu değerlerin nasıl toplandığı doğrulanmadı.\n\nDeğerler bölüm sayfasından alınmıştır. Boss ayrıntı sayfasına erişim 403 ile reddedildi. Fazlar, özel saldırılar ve dirençler doğrulanmadı.")
    stage = dict(id=1101, name="Otlak", difficulty="Normal", level=1, waves=10, gold=140, xp=155, boss="Goblin Hırsızı", source=link("stages/1101-pasture/"))
    profile("11_Maps/stage_1101.md", "Otlak", "Bölüm", stage["source"], "Normal, seviye 1, 10 dalga. Özet 140 altın ve 155 EXP verir. Boss Goblin Hırsızı'dır. Dizilimde Balçık ve Goblin de bulunur. Özet öldürme sayısı ile dizilim toplamı uyuşmadığından toplam doğrulanmadı.")
    stages = [stage]
    for ident, name, slug, level, waves, gold, xp, boss, hp, atk in STAGES:
        source = link(f"stages/{slug}/")
        stages.append(dict(id=ident, name=name, difficulty="Normal", level=level, waves=waves, gold=gold, xp=xp, boss=boss, boss_hp=hp, boss_attack=atk, source=source))
        profile(f"11_Maps/stage_{ident}.md", name, "Bölüm", source, f"Normal, seviye {level}. Bölüm ödülü {gold} altın ve {xp} EXP. Dizilimde {boss} bulunur. Gösterilen can {hp}, saldırı {atk}.\n\nDalga sayısı {waves if waves is not None else 'doğrulanmadı'}. Özet ve dizilim sayıları birbirinden farklı olabileceğinden toplam öldürme sayısı kesin kabul edilmedi.")
    runes = []
    for i, (name, branch, effect) in enumerate(RUNES, 1):
        runes.append(dict(name=name, branch=branch, effect=effect, id=None, source=link("runes/")))
        profile(f"07_Runes/rune_{i:03}.md", name, "Rün ailesi", link("runes/"), f"Dal {branch}. {effect}\n\nTekil düğüm kimliği, maliyeti ve kesin bağlantıları bu profilde doğrulanmadı.")
    nodes = []
    for ident, name, rank, following in RUNE_NODES:
        nodes.append(dict(id=ident, name=name, max_rank=rank, displayed_next=following, source=link("runes/")))
        next_text = ", ".join(map(str, following)) or "gösterilmiyor"
        profile(f"07_Runes/node_{ident:05}.md", name, "Rün düğümü", link("runes/"), f"Kimlik {ident}. Azami kademe {rank}. Tabloda sonraki düğümler {next_text}.\n\nBağlantı yönü tek başına satın alma ön koşulunu kanıtlamaz. Kademe başına maliyet ve sayısal etki bu kayıtta doğrulanmadı.")
    pets = []
    for i, (name, target, bonus, value) in enumerate(PETS, 1):
        pets.append(dict(name=name, unlock_target=target, kills=5000, online_only=True, bonus=bonus, displayed_value=value, source=link("pets/")))
        note = "Sayfanın genel kuralına göre çevrimdışı öldürmeler sayılmaz."
        profile(f"23_Pets/pet_{i:03}.md", name, "Evcil hayvan", link("pets/"), f"Açılma hedefi {target} için 5.000 öldürme. {note}\n\nSayfada {bonus} ve {value} değerleri gösterilir. Birim ve hesaplama tabanı burada doğrulanmadı. Sayfa pasiflerin hayvan takılı değilken de kalıcı olduğunu bildirir.")
    shards = [dict(name="Obsidyen Kırığı", id=111001, type="Süsleme malzemesi", source=link("items/materials/111001-obsidian-shard/")),
              dict(name="Soul Stone", id=None, type="Act boss giriş kaynağı", source=link("stages/"))]
    profile("08_Shards/soul_stone.md", "Soul Stone", "Taş", link("stages/"), "Act sonu bossuna girişte gerekir. Başarılı temizlemede tüketilir. Sayısal düşme oranı doğrulanmadı.")
    rewards = []
    for i, (name, condition, path) in enumerate(REWARDS, 1):
        rewards.append(dict(name=name, condition=condition, source=link(path)))
        profile(f"18_Rewards/reward_{i:03}.md", name, "Ödül örneği", link(path), f"Koşul veya kaynak değeri {condition}. Başarımlar için ek ödül verildiği doğrulanmadı.")
    data = dict(review_date=DATE, heroes=heroes, skills=skills, skill_tree_nodes=tree_nodes, enemies=enemies, bosses=bosses, items=items, stages=stages, runes=runes, rune_nodes=nodes, pets=pets, shards=shards, rewards=rewards)
    write("22_Structured_Data/curated.json", json.dumps(data, ensure_ascii=False, indent=2))
    section_data = {}
    for folder in CATEGORIES:
        if folder == "22_Structured_Data":
            continue
        for path in sorted((ROOT / folder).rglob("*.json")):
            section_data[path.relative_to(ROOT).as_posix()] = json.loads(path.read_text(encoding="utf-8"))
    write("22_Structured_Data/section_data.json", json.dumps(section_data, ensure_ascii=False, indent=2))
    build_index(urls, reviewed, data, section_data)


MECHANICS = [
    ("auto_battle", "Otomatik savaş", ["", "mechanics/"], "Üç kişilik ekip dalgalarla kendiliğinden savaşır. Stat hesabı sabit, toplamsal ve çarpımsal katkıları ayırır. Wiki DPS hesabına saldırı hızı, hasar ve beklenen kritik katkısını katar. Hedef seçiminin kesin sırası doğrulanmadı."),
    ("damage", "Hasar ve savunma", ["mechanics/"], "Wiki kaçınma ve blok kontrollerini direnç, zırh, hasar azaltma ve sabit emilimden önce sıralar. Blok hasarı yarıya indirir. Zırhın etkisi vuruş ve bölüm düzeyine bağlı olarak azalır. Tam zırh formülü doğrulanmadı."),
    ("skill_activation", "Yetenek etkinleşmesi", ["skills/", "heroes/"], "Yetenekler saldırı sayısı, bekleme süresi veya sürekli etkinlik ile sınıflandırılır. Kahraman ağacı, aktif ve pasif düğümleri açılma eşikleriyle gösterir. Puan kazanma hızı ve sıfırlama bedeli doğrulanmadı."),
    ("cube_conversion", "Küpte dönüşüm", ["cube/", "guide/cube-alchemy/"], "Simya eşya karşılığında altın ve Küp deneyimi sağlar. Sentez dokuz aynı dereceli girdiyi tek çıktıya dönüştürür. Kilit, saklanacak eşyaları toplu işlemlerden önce ayırmak için kullanılır. Yüksek derecelerde sonuç olasılıksaldır."),
    ("rune_tree", "Hesap geneli rünler", ["runes/"], "Seviye 3 sonrasında açılan ağaç takım yuvası, kaynak ve savaş istatistiklerini etkiler. Bazı dallar depolama ve otomatik kutu açmayı yönetir. Düğümler sıfırlanabilir olarak anlatılır."),
    ("boss_cost", "Boss giriş maliyeti", ["stages/"], "Act sonu bosslarında Soul Stone gerekir. Başarısız denemede taş harcanmaz. Bu kuralın diğer boss türlerine de uygulandığı doğrulanmadı."),
    ("offline", "Çevrimdışı kazanç", ["mechanics/", "runes/"], "Wiki çevrimdışı ödülü altın ve XP ile sınırlar ve sekiz saatlik üst sınır belirtir. XP son çıkış bölümüne bağlıdır. Rünler özelliği açabilir veya getiriyi artırabilir. Kutu verilmediği belirtilir."),
    ("drop_inference", "Kutu ve ganimet kaynakları", ["tools/drops/", "stages/1101-pasture/"], "Drop Bulucu kutu aileleri ile aşama düzeylerini eşleştirir. Wiki tam eşya düşüş tablosunun bulunmadığını belirtir. Kutu içi olasılık, düşman başına düşme olasılığı olarak kullanılamaz."),
    ("farm_rate", "Farm verimi", ["tools/farming/", "guide/best-farming-routes/"], "Saatlik verim için temizleme süresi ölçülür. Sabit süre modeli tüm aşamalara aynı süreyi uygular. Diğer model referans aşama ve toplam düşman canıyla tahmin yapar. Gerçek performans takım ve ekipmana bağlıdır."),
    ("gear_slots", "Ekipman yuvaları", ["cube/", "items/"], "Nadirlik, Decoration, Engraving ve Inscription yuvalarının kapasitesini etkiler. Farklı malzeme sınıfları farklı sayıda veya türde istatistik sağlar. Söküm kuşanılmamış eşya gerektirir ve malzemeyi tüketir."),
    ("pet_unlock", "Evcil hayvan açma", ["pets/"], "Wiki evcil hayvan bonusunu sahaya seçilmesinden bağımsız olarak kalıcı tanımlar. Çoğu belirli düşmanların çevrimiçi öldürülmesiyle açılır. Bazıları DLC ile ilişkilidir."),
]

DESIGNS = [
    ("auto_equip", "Otomatik kuşanma", "İncelenen TBH sayfaları otomatik kuşanma algoritmasını açıklamıyor. Bu yüzden TBH davranışı için öneri üretilemez.", "Noob Ways içindeki autoEquipBest kararına rol bazlı bir açıklama eklemeyi değerlendirin. Basit sürümde yalnız seçili stat ağırlıklarını ve değişim farkını gösterin. Destek rolünde iyileştirme kaybını test edin.", "Orta"),
    ("rune_tree", "Rün ağacı", "Hesap geneli pasifler uzun vadeli hedef sağlar. Tek baskın rota seçim çeşitliliğini azaltabilir.", "Mevcut rün ağacında takım yuvalarını açıkça gösterin. Daha küçük sürümde üç dal yeterli olabilir. Yeniden dağıtım kararını ve maliyetini oyuncuya gösterin.", "Orta"),
    ("hero_growth", "Kahraman gelişimi", "Seviye ve pasif eşikler yeni kararlar yaratır. Aynı anda çok fazla artış kaynağı okunabilirliği düşürür.", "Mevcut seviye ve yıldız artışlarını ayrı önizleyin. Rol başına bir tercih eklemek, ileride daha büyük bir ağaç gereksinimini azaltabilir. Güç artışını aynı bölümde ölçün.", "Düşük"),
    ("stars_shards", "Yıldızlar ve shard", "TBH yıldız sistemine ilişkin yeterli kanıt bulunmadı. Obsidyen Kırığı farklı bir malzeme olarak sınıflanır.", "Noob Ways'in beş Hero Shard ile yıldız yükseltmesini bağımsız tasarım olarak koruyun. Hedef kahramana yönlendirme ve sonraki yıldızın katkısını gösterin. Şanssız oyuncunun bekleme süresini izleyin.", "Düşük"),
    ("skills", "Yetenek ağacı", "Aktif ve pasif eşikler rol gelişimini görünür kılar. Her kahramana büyük bir ağaç eklemek dengeleme yükünü artırır.", "Önce mevcut tek aktif yeteneği okunur kılın. İki rol seçeneğiyle küçük bir prototip deneyin. Yetenek seçiminin bölüm sonucuna etkisini ölçün.", "Orta"),
    ("loot", "Eşya düşüşü ve üretim", "Kutu ve sentez fazla eşyaya değer kazandırır. Rastgele sonuçlar gereksiz tüketim hissi yaratabilir.", "Üçlü sentezi koruyup girdileri önizleyin. Kilitli eşyayı işlemden çıkarın. Gerçek düşme oranlarını simülasyonla ve oynanışla kontrol edin.", "Düşük"),
    ("combat", "Otomatik savaş", "Otomasyon takım kurma kararına ağırlık verir. Oyuncu yenilginin nedenini göremezse bekleme süresi anlamsızlaşır.", "Mevcut sahnede alınan hasar, iyileştirme ve yetenek tetiklerini ayırın. Yenilgi özetinde en baskın nedeni gösterin. Üç rolün katkısını karşılaştırın.", "Orta"),
    ("economy", "Kaynak ekonomisi", "Altın, eşya ve üretim arasındaki geri besleme eski eşyayı kullanılabilir tutar. Çok hızlı dönüşüm tüm maliyetleri önemsizleştirebilir.", "Altın girişini ve harcamayı bölüm başına kaydedin. Farm seçimini XP, altın ve shard hedeflerine göre sunun. Çevrimdışı ödül eklenecekse ayrı üst sınır deneyin.", "Orta"),
    ("prestige", "Uzun vadeli ilerleme", "TBH mekanikler sayfası prestij olmadığını bildirir. Rün ve evcil hayvanlar farklı uzun vadeli hedefler sağlar.", "Noob Ways'teki taç sistemini ayrı bir hipotez olarak değerlendirin. Sıfırlama önizlemesi ve açık onay kullanın. İlk yeniden ilerleme süresini ölçün.", "Orta"),
]


def build_index(urls, reviewed, data, section_data):
    sitemap = set(urls)
    failures = read_json("access_failures.json")
    archive = json.loads((ROOT / "22_Structured_Data/ARCHIVE_SUMMARY.json").read_text(encoding="utf-8"))
    ui = section_data.get("17_UI_UX/ETKILESIM_VERI.json", {})
    ui_evidence = section_data.get("17_UI_UX/ETKILESIM_RUNTIME_KANITI.json", {})
    ui_runtime = ui_evidence.get("totals", {})
    farm_runtime = ui_evidence.get("farming_planner", {})
    archive_relations = {}
    archive_targets = set()
    with (ROOT / "22_Structured_Data/ARCHIVE_LINKS.csv").open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            source, target = row["source_id"], row["target_source_id"]
            if source.startswith("tr~") and target.startswith("tr~"):
                archive_relations.setdefault(source, set()).add(target)
                archive_targets.add(target)
    all_urls = sorted(sitemap | set(reviewed) | archive_targets)
    known = set(all_urls)
    languages = {"en", "ja", "ko", "zh", "zh-tw", "fr", "es", "pl", "tr", "ru", "uk", "th", "vi", "id"}
    labels = {"heroes": "Kahramanlar", "skills": "Yetenekler", "items": "Eşyalar", "monsters": "Düşmanlar", "stages": "Bölümler", "runes": "Rünler", "cube": "Küp", "tools": "Araçlar", "guide": "Rehberler", "guides": "Rehberler", "mechanics": "Mekanikler", "pets": "Evcil hayvanlar", "grades": "Nadirlikler", "market": "Pazar", "achievements": "Başarımlar", "updates": "Güncellemeler", "tier-list": "Tier listesi"}
    reviewed_routes = {}
    for key in reviewed:
        reviewed_routes.setdefault(key.partition("~")[2], []).append(key)
    rows = []
    for url in all_urls:
        lang, _, route = url.partition("~")
        parts = route.strip("/").split("/")
        section = parts[0] if parts and parts[0] else "home"
        path = route.rstrip("/")
        parent = ""
        while "/" in path:
            path = path.rsplit("/", 1)[0]
            candidate = lang + "~" + path + "/"
            if candidate != url and candidate in known:
                parent = candidate
                break
        seen = url in reviewed
        related_ids = set(archive_relations.get(url, set()))
        if parent:
            related_ids.add(parent)
        kind = "detay" if len(parts) > 1 else "kategori veya araç"
        if section in {"about", "contact", "privacy", "terms"}:
            kind = "site bilgisi"
        hint = re.sub(r"^\d+-", "", parts[-1]).replace("-", " ").strip().capitalize() if route else "Ana sayfa"
        rows.append(dict(source_id=url, title=reviewed.get(url, ""), title_hint=hint if not seen else "",
                         title_hint_basis="Yoldan çıkarım, sayfa başlığı doğrulanmadı" if not seen else "",
                         category=labels.get(section, section), parent=parent,
                         access="içerik okundu" if seen else failures.get(url, "kontrol edilmedi"),
                         review="içerik okundu" if seen else "incelenmedi", content_type=kind,
                         related_source_ids=" | ".join(sorted(related_ids)), relation_basis="Arşiv HTML bağlantıları ve üst yol ilişkisi" if url in archive_relations else "Kaynak yolu üzerinden üst kategori çıkarımı",
                         route_key=route, reviewed_same_route=" | ".join(sorted(k for k in reviewed_routes.get(route, []) if k != url)),
                         language=lang, in_sitemap=str(url in sitemap).lower()))
    fields = list(rows[0])
    for name, selection in [("url_inventory.csv", rows), ("unreviewed_urls.csv", [r for r in rows if r["review"] == "incelenmedi"])]:
        with (ROOT / "22_Structured_Data" / name).open("w", encoding="utf-8-sig", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(selection)
    tr = [r for r in rows if r["language"] == "tr"]
    table = "\n".join(f"| {r['source_id']} | {r['title'] or 'Bilinmiyor'} | {r['category']} | {r['review']} |" for r in tr)
    write("00_Index/URL_INVENTORY.md", f"# URL envanteri\n\nTürkçe kayıtlar aşağıdadır. Tüm diller, üst yollar ve erişim durumları için CSV (../22_Structured_Data/url_inventory.csv) dosyasına bakın. Başlıklar yalnız okunan sayfalarda kaydedildi. CSV içindeki title_hint alanı okunmayan yollar için başlık tahminidir. Üst yol ilişkisi URL yapısından çıkarılır.\n\n| URL | Başlık | Kategori | Durum |\n|---|---|---|---|\n{table}")
    write("00_Index/SITE_MAP.md", "# Site haritası\n\nKaynak site haritaları ana harita (site~sitemap.xml) ve rehber haritası (site~sitemap-guides.xml). Dil varyantları ayrı URL olarak tutulur. Envanterde aynı URL tekrarlanmaz.\n\n" + "\n".join(f"- {title} ({link(path)})" for path, title in [(p, t) for p, t in [("", "Ana sayfa"), ("heroes/", "Kahramanlar"), ("skills/", "Yetenekler"), ("items/", "Eşyalar"), ("monsters/", "Düşmanlar"), ("stages/", "Bölümler"), ("cube/", "Küp"), ("runes/", "Rünler"), ("mechanics/", "Mekanikler"), ("database/", "Veritabanı")]]))
    write("00_Index/SOURCES.md", "# Kaynaklar\n\nAna kaynak resmi olmayan topluluk vikisidir. Alan adı `taskbarhero.org` olarak tutulur. `tr~` ve `en~` önekleri dil yolunu, `site~` site kökünü belirtir. Ardından gelen bölüm sayfa yoludur. Kaynak kimlikleri bağlantı içermez. Türkçe HTML tabloları kullanıcı tarafından sağlanan yerel arşivden okundu; ağ isteği yapılmadı. Arşiv eşlemesi 22_Structured_Data/ARCHIVE_MANIFEST.csv içinde bulunur.\n\nDeğerler oyun istemcisinde bağımsız doğrulanmadı. Sayfalarda izlenen sürüm v1.00.13 olarak görünür. Web erişimi bazı sayfalarda önbellek kullanmıştır.\n\n" + "\n".join(f"- {title} ({url})" for url, title in sorted(reviewed.items())) + "\n\nYerel proje karşılaştırması C:\\Users\\amilc\\Desktop\\three-js\\noobs-ways\\docs\\GDD.md, C:\\Users\\amilc\\Desktop\\three-js\\noobs-ways\\src\\game\\data.js ve C:\\Users\\amilc\\Desktop\\three-js\\noobs-ways\\src\\game\\rules.js dosyalarına dayanır.")
    remaining = sum(r["review"] == "incelenmedi" for r in rows)
    tr_routes = {r["route_key"] for r in rows if r["language"] == "tr"}
    all_route_paths = {r["route_key"] for r in rows if r["language"] != "site"}
    unique_other_routes = all_route_paths - tr_routes
    reviewed_route_paths = {r["route_key"] for r in rows if r["review"] == "içerik okundu"}
    unreviewed_unique_routes = len(all_route_paths - reviewed_route_paths)
    hero_details = section_data.get("02_Heroes/kahraman_ayrintilari.json", [])
    extra_skills = section_data.get("04_Skills/YETENEK_VERI.json", [])
    tree_ids = {n["id"] for n in data["skill_tree_nodes"]}
    tree_ids.update(n["dugum_kimligi"] for n in extra_skills)
    for hero in hero_details:
        tree_ids.update(n["tree_id"] for n in hero["selected_active"] + hero["selected_passive"])
    enemy_ids = {n["id"] for n in data["enemies"] if n["id"] is not None}
    enemy_ids.update(n["kimlik"] for n in section_data.get("09_Enemies/DUSMAN_VERI.json", []) if n["kimlik"] is not None)
    enemy_ids.update(n["kimlik"] for n in section_data.get("09_Enemies/IKI_DUSMAN_DETAYI.json", []) if n["kimlik"] is not None)
    enemy_ids.update(v["id"] for k, v in section_data.items() if k.startswith("09_Enemies/enemy_") and "id" in v)
    enemy_ids.update(n["id"] for n in section_data.get("09_Enemies/TUM_CANAVARLAR_ARSIV.json", {}).get("canavarlar", []) if n.get("id") is not None)
    skill_ids = {n["skill_id"] for h in hero_details for n in h["selected_active"] if n["skill_id"] is not None}
    skill_ids.update(n["yetenek_kimligi"] for n in extra_skills if n["yetenek_kimligi"] is not None)
    skill_ids.update(n["kimlik"] for n in section_data.get("04_Skills/AKTIF_AYRINTI_VERI.json", []))
    if "04_Skills/KUTSAL_ALAN_VERI.json" in section_data:
        skill_ids.add(section_data["04_Skills/KUTSAL_ALAN_VERI.json"]["kimlik"])
    skill_ids.update(v["id"] for v in section_data.get("04_Skills/SECILI_YETENEK_OLCEKLEMELERI.json", {}).get("yetenekler", []))
    skill_ids.update(n["id"] for n in section_data.get("04_Skills/TUM_YETENEKLER_ARSIV.json", {}).get("yetenekler", []) if n.get("id") is not None)
    stage_ids = {n["id"] for n in data["stages"]}
    stage_ids.update(n["kod"] for n in section_data.get("11_Maps/BOLUM_VERI.json", {}).get("secili_asamalar", []))
    stage_ids.update(section_data[p]["bolum"]["kod"] for p in ("11_Maps/GOLGE_CAYIRI_1102_VERI.json", "11_Maps/UCURUMUN_MERKEZI_4309_VERI.json") if p in section_data)
    stage_ids.add(section_data["11_Maps/VAHA_YOLU_VERI.json"]["kod"])
    stage_ids.update(v["asama"]["kod"] for k, v in section_data.items() if k.startswith("11_Maps/stage_") and "asama" in v)
    stage_ids.update(n["id"] for n in section_data.get("11_Maps/TUM_ASAMALAR_ARSIV.json", {}).get("asamalar", []) if n.get("id") is not None)
    item_extra = section_data.get("05_Items/EK_ORNEKLER_VERI.json", {})
    item_ids = {n["id"] for n in data["items"] if n["id"] is not None}
    if item_extra:
        item_ids.add(item_extra["safir"]["kimlik"])
        item_ids.update(n["kimlik"] for n in item_extra["kilic_kategori_ornekleri"])
    item_ids.update(n[0] for n in section_data.get("05_Items/KILIC_ILERELEME.json", {}).get("seviye_adlari", []))
    for path in ("05_Items/KALKAN_KATEGORISI_VERI.json", "05_Items/YUZUK_KATEGORISI_VERI.json"):
        item_ids.update(n["id"] for n in section_data.get(path, {}).get("adim_ornekleri", []))
    for path in ("05_Items/KALKAN_ADLANDIRILMIS_SEVIYELER.json", "05_Items/YUZUK_ADLANDIRILMIS_SEVIYELER.json"):
        item_ids.update(n["id"] for n in section_data.get(path, {}).get("adlandirilmis_seviyeler", []))
    if "05_Items/ESIRI_MUCEVHER_119001_VERI.json" in section_data:
        item_ids.add(section_data["05_Items/ESIRI_MUCEVHER_119001_VERI.json"]["id"])
    item_ids.update(n["kimlik"] for n in section_data.get("08_Shards/MALZEME_AYRINTI_VERI.json", {}).get("kayitlar", []))
    item_ids.update(n[2] for n in section_data.get("05_Items/AMULET_KATEGORI_VERI.json", {}).get("adlandirilmis_seviye", []))
    for path in ("05_Items/CIZME_KATEGORI_VERI.json", "05_Items/MIĞFER_KATEGORISI.json"):
        item_ids.update(n[2] for n in section_data.get(path, {}).get("adlandirilmis_seviyeler", []))
    for category in section_data.get("05_Items/SILAH_KATEGORILERI.json", {}).get("kategoriler", {}).values():
        item_ids.update(n[2] for n in category["adlandirilmis_seviyeler"])
    item_ids.update(n["id"] for n in section_data.get("05_Items/TUM_ESYA_AYRINTILARI_ARSIV.json", {}).get("esya_ayrintilari", []) if n.get("id") is not None)
    for category in section_data.get("05_Items/TUM_KATEGORI_ILERLEME_ARSIV.json", {}).get("kategoriler", []):
        for row in category.get("tables", [[]])[-1][1:]:
            if len(row) >= 3 and row[2].isdigit():
                item_ids.add(int(row[2]))
    remaining_tr = sum(r["language"] == "tr" and r["review"] == "incelenmedi" for r in rows)
    write("00_Index/RESEARCH_STATUS.md", f"""# Araştırma durumu

Türkçe arşivdeki {archive['canonical_turkish_pages']} sayfa çevrimdışı işlendi. Site haritasındaki Türkçe URL'lerin tamamı arşivde bulundu; {remaining_tr} Türkçe URL içerik incelemesi bekliyor. Diğer dil kopyaları ve oyun içi davranışlar aynı kapsamda doğrulanmadı.

- İncelenmeyen URL'ler (../22_Structured_Data/unreviewed_urls.csv)
- Tüm URL'ler (../22_Structured_Data/url_inventory.csv)
- Türkçe önceliklidir. İngilizce rehberler karşılaştırma için okundu.
- Tarayıcıda 10 tekil wiki sayfasında 13 tablo panosu, 950 filtre birleşimi, 39 sıralama seçeneği, arama ve sıfırlama denendi. Farm planlayıcısında 120 aşama için süre, HP modeli, bonus, filtre, sıralama ve sıfırlama davranışı çalıştırıldı. Tüm dinamik sayfa durumları tek tek denenmedi.
- Devam ederken önce site koşullarını kontrol edin. Toplu kazıma için site sahibinden izin alın. İzin yoksa sayfaları seçerek okuyun, yalnız doğrulanmış notları ekleyin.
- Yeni okunan sayfaları reviewed_pages.json dosyasına ekleyin, build.py içindeki ilgili profilleri güncelleyin ve yerel üreticiyi çalıştırın.
- Yerel arşiv eşlemesi ARCHIVE_MANIFEST.csv içindedir. 790 HTML sayfasını yeniden ayrıştırmak için import_archive.py çalıştırın.
""")
    folders = list(CATEGORIES)
    write("00_Index/README.md", "# Taskbar Hero bilgi bankası\n\nBu çalışma bir topluluk vikisine dayanan kısmi araştırmadır. Doğrulanmış bilgi, çıkarım ve tasarım önerileri ayrı tutulur. Oyun istemcisi üzerinde test yapılmadı.\n\n- Site haritası (SITE_MAP.md)\n- URL envanteri (URL_INVENTORY.md)\n- Araştırma durumu (RESEARCH_STATUS.md)\n- Kaynaklar (SOURCES.md)\n- Son rapor (../FINAL_RESEARCH_REPORT.md)\n\n## Kategoriler\n\n" + "\n".join(f"- {CATEGORIES[f][0]} (../{f}/README.md)" for f in folders))
    write("19_Game_Mechanics/INDEX.md", "# Mekanik notları\n\n" + "\n".join(f"- {title} ({slug}.md)" for slug, title, _, _ in MECHANICS))
    for slug, title, refs, body in MECHANICS:
        write(f"19_Game_Mechanics/{slug}.md", f"# {title}\n\n## Kaynakta bildirilen bilgi\n\n{body}\n\n## Kaynaklar\n\n{sources(refs)}")
    write("20_Design_Analysis/INDEX.md", "# Tasarım değerlendirmeleri\n\n" + "\n".join(f"- {title} ({slug}.md)" for slug, title, _, _, _ in DESIGNS))
    for slug, title, observation, proposal, effort in DESIGNS:
        write(f"20_Design_Analysis/{slug}.md", f"# {title}\n\n## Kaynakla ilişki\n\n{observation}\n\n## Tasarım yorumu\n\n{proposal}\n\n## Uygulama zorluğu\n\n{effort}. Bu tahmin Noob Ways prototipi içindir.\n\n## İlgili kaynaklar\n\n- {link('runes/')}\n- {link('cube/')}\n- {link('mechanics/')}\n- Yerel uyarlama (../21_Noob_Ways_Integration/README.md)")
    write("99_Research_Logs/README.md", """# Araştırma günlüğü

2026-12-27 tarihinde iki herkese açık site haritası okundu. robots.txt tüm yolları izinli gösterdi. Kullanım koşulları büyük ölçekli kazımayı ve geniş yeniden yayımı sınırlıyor. Bu nedenle içerik indirme döngüsü oluşturulmadı. Kaynak listesi site haritasından gelir.

Kaynak kimliklerinde ayırıcıdan önce dil, sonra sayfa yolu bulunur. site kimliği site kökünü veya site düzeyindeki dosyayı belirtir. Kimlikler bağlantı içermez. Kaynak Taskbar Hero topluluk vikisidir.

Tarayıcıda seçilmiş 10 tekil sayfada 13 filtre panosu sınandı: toplam 950 filtre birleşimi ve 39 sıralama seçeneği geçti; her panoda eşleşen/eşleşmeyen arama ile sıfırlama denendi. Farm planlayıcısında 120 aşama için süre ve bonus hesabı, HP modeli, seviye/zorluk filtreleri, altın sıralaması ve varsayılanlara sıfırlama geçti. Kategori araçlarının tüm etkileşimleri denenmedi.

build.py yalnız yerel dosyalardan üretim yapar. Bu klasörde python build.py ile üretim, python check.py ile kontrol yapılır. reviewed_pages.json içerik okuma kaydıdır. sitemap_urls.json keşif anındaki kimlik listesidir. access_failures.json doğrulanmış erişim hatalarını içerir. İncelenmeyen kayıtlar erişim hatası olduğu anlamına gelmez.
""")
    for folder in folders:
        directory = ROOT / folder
        entries = sorted(p.relative_to(directory).as_posix() for p in directory.rglob("*")
                         if p.is_file() and p.name != "README.md" and p.suffix in {".md", ".json", ".csv"})
        if entries:
            with (directory / "README.md").open("a", encoding="utf-8") as f:
                f.write("\n## Dosyalar\n\n" + "\n".join(f"- {p}" for p in entries) + "\n")
    write("FINAL_RESEARCH_REPORT.md", f"""# Araştırma raporu

Türkçe araştırma, kullanıcının sağladığı yerel HTTrack arşivindeki 790 HTML dosyasının çevrimdışı ayrıştırılmasıyla genişletildi. Her dosyada başlıklar, tablolar ve site içi bağlantılar işlendi; tekrar eden anlık görüntüler ayrı kaynak olarak tutuldu. Dışarıya toplu istek gönderilmedi. Türkçe arşivdeki 623 tekil rota tamamlandı.

| Ölçüt | Sayı |
|---|---:|
| Site haritalarında benzersiz URL | {len(sitemap)} |
| Ek bağlantılar dahil keşfedilen URL | {len(rows)} |
| İçeriği okunan URL | {len(reviewed)} |
| İncelenmeyen URL | {remaining} |
| Türkçe incelenmemiş URL | {remaining_tr} |
| Benzersiz rota yolu | {len(all_route_paths)} |
| Türkçe karşılığı olmayan tekil rota | {len(unique_other_routes)} |
| İncelenmemiş tekil rota | {unreviewed_unique_routes} |
| Türkçe kaynak kimliği | {sum(r['language'] == 'tr' for r in rows)} |
| Yerel arşiv HTML sayfası | {archive['archive_html_pages']} |
| Arşivde tekil Türkçe rota | {archive['canonical_turkish_pages']} |
| Masaüstü başlangıç URL listesi | {archive['provided_turkish_url_count']} |
| Başlangıç listesinin dışında bulunan arşiv rotası | {archive['archive_routes_beyond_provided_list']} |
| Sitemap dışında bulunan arşiv rotası | {archive['canonical_pages_outside_sitemap']} |
| Hash veya sorgu anlık görüntüsü | {archive['query_or_hash_snapshots']} |
| Kaynakta filtre panosu bulunan HTML dosyası | {ui.get('pages_with_filter_panel', 0)} |
| Arşivdeki filtre panosu örneği | {ui.get('controls', {}).get('data-table-filter', 0)} |
| Arşivdeki filtre seçim alanı | {ui.get('controls', {}).get('data-filter-key', 0)} |
| Seçilmiş wiki sayfalardaki çalışma zamanı filtre birleşimi | {ui_runtime.get('filter_combinations', 0)} |
| Seçilmiş wiki sayfalardaki çalışma zamanı sıralama seçeneği | {ui_runtime.get('sort_configurations', 0)} |
| Farm planlayıcısında canlı doğrulanan aşama | {farm_runtime.get('row_count', 0) if farm_runtime.get('passed') else 0} |
| Tekil Drop Bulucu tablo kümesi | {archive['unique_drop_table_sets']} |
| Tekil yerel iç bağlantı ilişkisi | {archive['internal_link_edges']} |
| Arşiv aşama ayrıntısı | {len(section_data.get('11_Maps/TUM_ASAMALAR_ARSIV.json', {}).get('asamalar', []))} |
| Arşiv canavar ayrıntısı | {len(section_data.get('09_Enemies/TUM_CANAVARLAR_ARSIV.json', {}).get('canavarlar', []))} |
| Arşiv yetenek ayrıntısı | {len(section_data.get('04_Skills/TUM_YETENEKLER_ARSIV.json', {}).get('yetenekler', []))} |
| Arşiv eşya ayrıntısı | {len(section_data.get('05_Items/TUM_ESYA_AYRINTILARI_ARSIV.json', {}).get('esya_ayrintilari', []))} |
| Ekipman kategorisi | {len(section_data.get('05_Items/TUM_KATEGORI_ILERLEME_ARSIV.json', {}).get('kategoriler', []))} |
| Ekipman nadirlik kayıt sayımı | {section_data.get('05_Items/EKIPMAN_NADIRLIK_OZETI.json', {}).get('varyant_sayimi', 0)} |
| Adlandırılmış ekipman seviye satırı | {section_data.get('05_Items/EKIPMAN_NADIRLIK_OZETI.json', {}).get('adlandirilmis_seviye_satiri', 0)} |
| Rün ağacı düğüm satırı | {max(0, len(section_data.get('07_Runes/RUN_AGACI_ARSIV.json', {}).get('sayfalar', [{}])[0].get('tables', [[]])[0]) - 1) if section_data.get('07_Runes/RUN_AGACI_ARSIV.json', {}).get('sayfalar') else 0} |
| İncelenmemiş diğer dil URL'si (Türkçe rota okundu) | {sum(r['review'] == 'incelenmedi' and bool(r['reviewed_same_route']) for r in rows)} |
| Doğrulanmış erişim başarısızlığı | {len(failures)} |
| Markdown dosyası | {sum(1 for _ in ROOT.rglob('*.md')) + int(not (ROOT / 'FINAL_RESEARCH_REPORT.md').exists())} |
| JSON ve CSV dosyası | {sum(1 for p in ROOT.rglob('*') if p.suffix in {'.json', '.csv'})} |
| Bölüm veri dosyası | {len(section_data)} |
| Kategori klasörü | {len(CATEGORIES)} |
| Kahraman profili | {len(data['heroes'])} |
| Eşya ve malzeme profili | {len(data['items'])} |
| Kimlikle tekilleştirilmiş eşya örneği | {len(item_ids)} |
| Düşman profili | {len(data['enemies'])} |
| Bilinen kimlikle tekilleştirilmiş düşman | {len(enemy_ids)} |
| Bölüm verisindeki boss örneği | {len(section_data.get('10_Bosses/VERI.json', {}).get('bosslar', []))} |
| Yetenek notu | {len(data['skills'])} |
| Kimlikle tekilleştirilmiş yetenek ayrıntısı | {len(skill_ids)} |
| Yetenek ağacı düğümü | {len(data['skill_tree_nodes'])} |
| Bölüm verileriyle tekilleştirilmiş ağaç düğümü | {len(tree_ids)} |
| Bölüm profili | {len(data['stages'])} |
| Kodla tekilleştirilmiş bölüm örneği | {len(stage_ids)} |
| Rün düğümü örneği | {len(data['rune_nodes'])} |
| Evcil hayvan örneği | {len(data['pets'])} |
| Evcil hayvan tablosu kaydı | {len(json.loads((ROOT / '23_Pets/TUM_EVCIL_HAYVANLAR.json').read_text(encoding='utf-8'))['evcil_hayvanlar'])} |
| Başarım tablosu kaydı | {sum(1 for _ in csv.DictReader((ROOT / '18_Rewards/BASARIMLAR.csv').read_text(encoding='utf-8').splitlines()))} |
| Mekanik notu | {len(MECHANICS)} |
| Rün ailesi örneği | {len(data['runes'])} |
| Taş ve kırık örneği | {len(data['shards'])} |
| Ödül örneği | {len(data['rewards'])} |

Boss listesinde {len(data['bosses'])} Act sonu adı bulunur. Ayrıntı savaş davranışları incelenmedi. Erişim başarısızlığı sayısı doğrulanmış site hatalarını ifade eder. Web aracının doğrudan açamadığı, bağlantıdan açılan örnekler günlükte kayıtlıdır.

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
""")


if __name__ == "__main__":
    main()
