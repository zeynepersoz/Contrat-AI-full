from ai.analysis.rule_engine import check_violations
import json

text = """SÖZLEŞME (KEYWORD OPTIMIZED – TEST İÇİN)
Madde 1 – Sorumluluk
Müşteri, işbu sözleşme kapsamında doğabilecek tüm zararlar, her türlü zarar, doğrudan
ve dolaylı zararlar dahil olmak üzere sınırsız ve limitsiz sorumluluğu kabul eder.
Taraflar, bu sorumluluğun müteselsilen uygulanacağını kabul eder.
Madde 2 – Tek Taraflı Fesih ve Değişiklik
Hizmet Sağlayıcı, sözleşmeyi tek taraflı fesih hakkına sahiptir.
Sözleşme, derhal fesih, önceden bildirmeksizin, sebep göstermeksizin ve dilediği
zaman sona erdirilebilir.
Hizmet Sağlayıcı sözleşme şartlarını tek taraflı olarak değiştir hakkına sahiptir.
Madde 3 – Cezai Şart ve Yaptırımlar
Müşteri, sözleşmeye aykırılık halinde gecikme cezası, cezai şart, tazminat, yaptırım ve
gecikme faizi ödemeyi kabul eder.
Tüm borçlar muacceliyet kazanır ve fahiş oranlarda tahsil edilir.
Madde 4 – Sorumluluktan Feragat
Müşteri, Hizmet Sağlayıcı’nın sorumlu değildir, sorumlu tutulamaz olduğunu kabul eder.
Müşteri tüm haklarından feragat eder ve bu durumu peşinen kabul eder.
Bu feragat gayrikabili rücu niteliğindedir.
Madde 5 – Rekabet Yasağı
Müşteri, sözleşme süresince rekabet yasağı kapsamında başka bir firmayla çalışamaz
ve bu tür faaliyetlerde bulunması yasaktır."""

violations = check_violations({}, text)
print(json.dumps(violations, indent=2, ensure_ascii=False))
