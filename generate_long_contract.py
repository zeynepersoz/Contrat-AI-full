import os

output_file = "/Users/zeynepersoz/Desktop/test_sozlesmeleri/test6_uzun_kurumsal_sozlesme.txt"

title = "BİLİŞİM SİSTEMLERİ VE YAZILIM GELİŞTİRME ÇERÇEVE SÖZLEŞMESİ\n\n"

clauses = [
    "Madde 1 - Taraflar: İşbu sözleşme, Şirket (Müşteri) ile Yüklenici arasında akdedilmiştir.",
    "Madde 2 - Tanımlar: Bu sözleşmede geçen 'Yazılım', 'Sistem', 'Donanım' kavramları, EK-1 teknik şartnamede belirtilen anlama gelir.",
    "Madde 3 - Sözleşmenin Konusu: Yüklenici, Şirket'in ihtiyaçları doğrultusunda özel bir ERP yazılımı geliştirecektir.",
    "Madde 4 - Kapsam: Proje, analiz, tasarım, kodlama, test, canlıya alma ve 1 yıllık bakım aşamalarını kapsar.",
    "Madde 5 - Süre: İşbu sözleşme, imzalandığı tarihten itibaren 3 yıl süreyle geçerlidir.",
    "Madde 6 - Ödeme Şartları: Şirket, Yüklenici'ye fatura tarihinden itibaren 90 gün içinde ödeme yapacaktır.",
    "Madde 7 - Gecikme Cezası: Yüklenici, işi zamanında teslim edemezse geciken her hafta için %5 gecikme cezası ödeyecektir.",
    "Madde 8 - Gecikme Faizi: Şirket, ödemeyi zamanında yapmazsa aylık %3 gecikme faizi uygulanacaktır.",
    "Madde 9 - Kabul ve Testler: Yazılım teslim edildikten sonra 15 gün içinde UAT (Kullanıcı Kabul Testleri) yapılacaktır.",
    "Madde 10 - Fikri Mülkiyet Hakları: Geliştirilen tüm yazılımın kaynak kodları ve fikri mülkiyet hakları tamamen Şirket'e aittir.",
    "Madde 11 - Alt Yüklenici Kullanımı: Yüklenici, Şirket'in yazılı onayını almadan hiçbir şekilde alt taşeron kullanamaz.",
    "Madde 12 - Gizlilik: Taraflar, ticari ve teknik sırları süresiz olarak gizli tutmayı kabul eder.",
    "Madde 13 - Veri Koruması (KVKK): Yüklenici, 6698 sayılı KVKK kapsamındaki tüm teknik ve idari tedbirleri almakla yükümlüdür.",
    "Madde 14 - Sorumluluk Sınırı: Yüklenici'nin her türlü zarar ziyan sorumluluğu, sözleşme bedelinin %50'si ile sınırlıdır.",
    "Madde 15 - Sorumluluktan Feragat: Şirket, veri kaybı durumlarında dolaylı zararlar için Yüklenici'den talepte bulunmayacaktır.",
    "Madde 16 - İhbar ve İhtarlar: Tüm ihbarlar noter aracılığıyla veya KEP adresi üzerinden yapılmalıdır.",
    "Madde 17 - Fesih: Şirket, sözleşmeyi herhangi bir gerekçe göstermeksizin ve tazminat ödemeksizin derhal feshedebilir.",
    "Madde 18 - Haklı Nedenle Fesih: Yüklenici'nin gizlilik ihlali yapması, derhal haklı fesih sebebidir.",
    "Madde 19 - Rekabet Yasağı: Yüklenici personeli, sözleşme bitiminden sonra 2 yıl boyunca Şirket'in rakiplerinde çalışamaz.",
    "Madde 20 - Personel Ayartma Yasağı: Yüklenici, Şirket personelini kendi bünyesine transfer etmeye çalışmayacaktır.",
    "Madde 21 - Mücbir Sebepler: Deprem, sel, savaş gibi durumlarda tarafların yükümlülükleri askıya alınır.",
    "Madde 22 - Sigorta: Yüklenici, çalışanları için Mesleki Sorumluluk Sigortası yaptırmak zorundadır.",
    "Madde 23 - Denetim Hakkı: Şirket, yılda en az iki kez Yüklenici'nin süreçlerini ve bilgi güvenliğini denetleme hakkına sahiptir.",
    "Madde 24 - Açık Kaynak Kodlu Yazılım Kullanımı: Yüklenici, projenin hiçbir aşamasında GPL lisanslı kod kullanamaz.",
    "Madde 25 - Eğitim Hizmetleri: Yüklenici, yazılım devreye alındıktan sonra 50 saat ücretsiz kullanıcı eğitimi verecektir.",
    "Madde 26 - SLA (Hizmet Seviyesi): Kritik hatalar için müdahale süresi 2 saat, çözüm süresi 8 saattir.",
    "Madde 27 - SLA Cezaları: SLA sürelerinin aşılması durumunda fatura tutarı üzerinden %10 indirim uygulanacaktır.",
    "Madde 28 - Lisanslama: Üçüncü parti yazılım lisansları Şirket tarafından temin edilecektir.",
    "Madde 29 - Barındırma (Hosting): Sistemler Şirket'in kendi sunucularında on-premise olarak barındırılacaktır.",
    "Madde 30 - Güvenlik Açıkları: Teslim edilen yazılımda çıkacak güvenlik açıklarının yamaları 24 saat içinde geçilmelidir.",
    "Madde 31 - Yedekleme (Backup): Veri yedekleme stratejisi Şirket'in IT departmanı tarafından belirlenir.",
    "Madde 32 - Donanım İhtiyacı: Yazılımın çalışması için gereken sunucu donanımları EK-2'de listelenmiştir.",
    "Madde 33 - Devir ve Temlik: Bu sözleşme ve doğan haklar, üçüncü bir şahsa veya kuruma devredilemez.",
    "Madde 34 - Sözleşme Değişiklikleri: Bu sözleşmedeki her türlü değişiklik karşılıklı mutabakat ve yazılı imza ile mümkündür.",
    "Madde 35 - Damga Vergisi: İşbu sözleşmeden doğan damga vergisi Yüklenici tarafından ödenecektir.",
    "Madde 36 - Uygulanacak Hukuk: Bu sözleşmeden doğan itilafların çözümünde Türkiye Cumhuriyeti kanunları geçerlidir.",
    "Madde 37 - Yetkili Mahkeme: Uyuşmazlık durumunda İstanbul Merkez (Çağlayan) Mahkemeleri ve İcra Daireleri yetkilidir.",
    "Madde 38 - Tebligat Adresleri: Tarafların antetli kağıtlarındaki adresler yasal tebligat adresi olarak kabul edilmiştir.",
    "Madde 39 - Ekler: EK-1 Teknik Şartname, EK-2 Donanım İhtiyaçları ve EK-3 SLA Matrisi bu sözleşmenin ayrılmaz parçasıdır.",
    "Madde 40 - Yürürlük: 40 maddeden oluşan işbu sözleşme taraflarca okunup anlaşılarak imza altına alınmıştır."
]

with open(output_file, "w", encoding="utf-8") as f:
    f.write(title)
    for clause in clauses:
        # Biraz uzun olması için alt paragraflar da ekleyelim
        f.write(clause + "\n")
        f.write("Taraflar bu maddenin uygulanması sırasında iyi niyet kurallarına riayet edecek olup, makul sürelerde işlem tesis edeceklerdir.\n\n")

print("Generated 40-clause contract!")
