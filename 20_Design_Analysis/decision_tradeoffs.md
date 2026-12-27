# Sistemlerin tasarım açısından karşılaştırılması

## Kapsam ve kanıt

Bu dosya bir tasarım değerlendirmesidir. Taskbar Hero için yerel araştırmada bildirilen bilgiler ile Noob Ways prototipindeki uygulama ayrı tutulur. Kaynak tanımları araştırma kayıtlarında kullanılan mekanik adları ve yerel proje dosyalarıdır. Uygulama zorluğu göreceli bir tahmindir ve çalışma süresi taahhüdü içermez.

## Karar tablosu

| Sistem | Oyuncuya katkı | Risk | Noob Ways için karar | Zorluk |
|---|---|---|---|---|
| Otomatik savaş | Takım kurma ve gelişim kararlarının sonucunu sürekli gösterir | Yenilginin nedeni görünmez kalabilir | Hasar, iyileştirme ve düşman vuruşunu olay bazında özetle | Düşük |
| Otomatik kuşanma | Tekrarlanan eşya yönetimini azaltır | Sıralı seçim tüm takım için en iyi dağılımı bulmayabilir | Var olan rol puanlarını koru, değişiklik gerekçesini göster | Düşük |
| Eşya sentezi | Fazla ganimeti ilerlemeye dönüştürür | Değerli bir eşya yanlışlıkla tüketilebilir | Üç girdiyi ve sonucu önceden göster, takılı eşyaları dışarıda tut | Orta |
| Rünler | Altın için uzun vadeli hedef oluşturur | Tek bir dal tüm seçimleri gölgede bırakabilir | Takım yuvaları ile savaş ve ekonomi etkilerini ayrı göster | Orta |
| Yıldız ve seviye | Kahraman gelişimini anlaşılır kılar | Aynı anda gelen artışların katkısı karışabilir | Her artışın maliyetini ve sonuç istatistiklerini ayrı göster | Düşük |
| Kaynak ekonomisi | Farklı farm hedefleri yaratır | Altın üretimi harcamaları aşarsa seçimler önemsizleşir | Bölüm bazında giriş ve harcama ölç | Orta |
| Prestij | Uzun vadede yeni bir başlangıç nedeni sağlar | Sıfırlama kayıp hissi yaratabilir | Korunan ve silinen kaynakları onay öncesinde listele | Orta |

## Kaynakta gözlenen ile öneri arasındaki sınır

Araştırmanın auto_battle kaydı otomatik savaşı ve stat katkılarını anlatır. drop_inference kaydı kutu içi dağılım ile düşman başına düşme olasılığının farklı olduğunu belirtir. rune_tree kaydı hesap geneli rün etkilerini ve bazı açılabilir özellikleri özetler. skill_activation kaydı farklı tetikleme biçimlerini ayırır. Bunlar Noob Ways için doğrudan kural oluşturmaz.

Araştırmada otomatik kuşanmanın kesin algoritması, tüm düşme olasılıkları ve bir yıldız sisteminin ayrıntıları doğrulanmadı. Bu sistemler için öneriler prototipin kendi kuralları üzerinden değerlendirilmelidir.

## Ölçüm yaklaşımı

Her karşılaştırmada aynı bölüm, aynı takım ve benzer ekipmanla başlangıç durumunu kaydet. Savaş süresi, alınan hasar, etkin iyileştirme, kazanılan altın ve tüketilen kaynakları ayrı ölç. Rastgelelik varsa tek karşılaşmayı genelleme. Öneriyi önce küçük bir örnek grupta dene ve sonuç değişkenliğini de kaydet.

Yeni bir mekanik ekleme kararı oyuncunun anlamlı bir seçim yapıp yapmadığına bağlıdır. Sadece daha büyük sayı göstermek için eklenen bir katman, arayüz ve dengeleme maliyeti doğurur.
