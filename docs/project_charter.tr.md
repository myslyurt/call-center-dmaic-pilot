> **Dil / Language:** [English](project_charter.md) | **Türkçe**

# Proje Tüzüğü ve Vaka Hikâyesi

## 1. Operasyonel Gerilim
Satış sonrası destek ekiplerinde en sinsi problem, metriklerin birbirini maskelemesidir. Ortalama işlem süresi (AHT) hedefte görünürken; eksik kapanan kayıtlar, yanlış yönlendirmeler ve net olmayan makro metinleri müşteri tarafında tekrar temasa dönüşebilir. Üstelik genel ortalamalar vardiya ve kıdem kırılımındaki keskin sapmaları yutar.

## 2. Neden Genel Eğitim Değil, Hedefli Pilot?
Hacim veya CSAT düştüğünde refleks çoğu zaman "tüm ekibe eğitim" olur. Ancak bu yaklaşım:
- Operasyonel kapasiteyi aynı anda kilitler,
- Hangi müdahalenin işe yaradığını ölçülemez kılar,
- Gerçek kök neden (örneğin 2–3 ana kategori veya bilgi tabanı boşluğu) çözülmeden kalabilir.

## 3. DMAIC & Deneysel Yaklaşım
- **Define / Measure:** Ham destek verisinde eksik veri, kanal/zaman kırılımı, süre dağılımı ve FCR/tekrar temas proxy'leri tanımlanır.
- **Analyze:** Pareto (80/20) ve segment karşılaştırmalarıyla en yüksek kaldıraçlı kök nedenler seçilir.
- **Improve:** Seçilen odakta 10 kişilik mikro koçluk pilotu kurgulanır; etki, eşleştirilmiş kontrol grubu ile DiD mantığında değerlendirilir.
- **Control:** Karar yalnızca tek bir iyileşmeye değil guard-rail eşiklerine bağlanır (AHT şişmesi, CSAT düşüşü veya tekrar oranı bozulursa pilot revize edilir / durdurulur).

## 4. Kapsam ve Dürüstlük Notu
Bu repo halka açık veri seti ve kontrollü pilot simülasyonu/analizi üzerine kuruludur; canlı kurum içi PII verisi içermez. Proxy metriklerin sınırları ve varsayımlar açıkça raporlanır.