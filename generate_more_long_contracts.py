import os

base_dir = "/Users/zeynepersoz/Desktop/test_sozlesmeleri"
os.makedirs(base_dir, exist_ok=True)

contracts = {
    "test7_uzun_kira_sozlesmesi.txt": {
        "title": "TİCARİ GAYRİMENKUL KİRA SÖZLEŞMESİ\n\n",
        "clauses": [f"Madde {i} - " + "Kiralayan ve Kiracı arasındaki yükümlülükler." for i in range(1, 36)],
        "extras": [
            "Kira bedeli, her ayın ilk iş günü peşin olarak 100.000 TL şeklinde ödenecektir.",
            "Ödemede 5 günden fazla gecikme olursa aylık %10 gecikme faizi uygulanır ve tahliye sebebi sayılır.",
            "Kiracı, mecuru alt kiraya veremez ve devredemez.",
            "Sözleşme süresi 10 yıldır. Fesih ancak tarafların makul bir anlaşmasıyla yapılabilir.",
            "Kiracı, mecur içinde yapacağı tadilatlarda Kiralayan'dan önceden onay almak zorundadır."
        ]
    },
    "test8_uzun_distributorluk_sozlesmesi.txt": {
        "title": "TEK SATICILIK VE DİSTRİBÜTÖRLÜK SÖZLEŞMESİ\n\n",
        "clauses": [f"Madde {i} - " + "Distribütörlük bölge ve satış şartları." for i in range(1, 33)],
        "extras": [
            "Distribütör, ürünleri sadece Türkiye sınırları içerisinde satabilir.",
            "Aylık minimum alım kotası 500.000 USD'dir. Kotaların tutturulamaması fesih sebebidir.",
            "Üretici, önceden bildirmeksizin tek taraflı fesih hakkına sahiptir.",
            "Distribütör, üreticinin belirlediği fiyat listesinin dışına makul ölçülerde çıkamaz.",
            "Rekabet yasağı gereği distribütör, sözleşme bitiminden sonra 5 yıl rakip ürün satamaz."
        ]
    },
    "test9_uzun_insaat_sozlesmesi.txt": {
        "title": "İNŞAAT YAPIM VE ESER SÖZLEŞMESİ\n\n",
        "clauses": [f"Madde {i} - " + "Yüklenici ve İş Sahibi arasındaki inşaat proje kuralları." for i in range(1, 41)],
        "extras": [
            "İnşaatın toplam bedeli 15.000.000 TL olup hakediş usulüne göre 120 gün vadeli ödenecektir.",
            "İşin zamanında bitirilmemesi halinde geciken her gün için %5 fahiş cezai şart uygulanır.",
            "İş sahibi, gerekli gördüğünde projeyi durdurma ve dilediği an tazminatsız feshetme hakkına sahiptir.",
            "Alt yüklenici kullanımı tamamen iş sahibinin inisiyatifine bırakılmıştır.",
            "Yüklenici, iş sahasındaki her türlü iş kazasından sınırsız sorumludur."
        ]
    },
    "test10_uzun_ortak_girisim.txt": {
        "title": "JOINT VENTURE (ORTAK GİRİŞİM) SÖZLEŞMESİ\n\n",
        "clauses": [f"Madde {i} - " + "Ortakların kar paylaşımı ve yönetim hakları." for i in range(1, 36)],
        "extras": [
            "Kar paylaşımı, tarafların projeye sağladığı katkıya göre zamanı geldiğinde belirlenir.",
            "Ortaklardan biri ayrılmak isterse, payını diğer ortağa değerinin %50'sine devretmek zorundadır.",
            "Gizlilik yükümlülüğü sonsuza kadar devam edecek olup, ihlali halinde 10 Milyon TL ceza ödenir.",
            "Yönetim kurulu kararları çoğunluk sağlanarak mümkün olan en kısa sürede alınır.",
            "Fikri mülkiyet hakları ortaklaşa kullanılacak olup, izinsiz paylaşımı ağır kusur sayılır."
        ]
    }
}

for filename, data in contracts.items():
    filepath = os.path.join(base_dir, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(data["title"])
        for idx, clause in enumerate(data["clauses"]):
            if idx < len(data["extras"]):
                # İlk birkaç maddeye spesifik ihlal kurallarını koy
                content = f"Madde {idx+1} - {data['extras'][idx]}"
            else:
                # Kalan maddelere dolgu metinleri koy
                content = clause + " Taraflar bu maddenin uygulanması hususunda azami gayret gösterecek ve gereken sürede yükümlülüklerini yerine getirecektir. Bu durum her iki tarafın menfaatine uygun olarak yorumlanacaktır."
            f.write(content + "\n\n")

print("Created 4 more long contracts!")
