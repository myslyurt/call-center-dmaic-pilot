<p align="right">
  <strong>🌐 Dil:</strong> <a href="README.md">🇬🇧 English</a> | <strong>🇹🇷 Türkçe</strong>
</p>

# 📞 Çağrı Merkezi Operasyon, Kalite (QA) ve Temsilci Performans Optimizasyonu

<p>
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/%C3%87er%C3%A7eve-DMAIC-2f855a" alt="Çerçeve DMAIC">
  <img src="https://img.shields.io/badge/ML-Scikit--Learn%20%7C%20XGBoost-F7931E" alt="ML Scikit-Learn XGBoost">
  <img src="https://img.shields.io/badge/Notebook-0%20Hata%20%7C%2015%20G%C3%B6rsel-2b6cb0" alt="Notebook 0 Hata 15 Görsel">
  <a href="https://www.linkedin.com/in/yesilyurt-murat"><img src="https://img.shields.io/badge/LinkedIn-Murat%20Ye%C5%9Filyurt-0A66C2?logo=linkedin&logoColor=white" alt="LinkedIn Murat Yeşilyurt"></a>
</p>

> **Çağrı Merkezi Süpervizörü ve Kalite Güvence (QA)** bakış açısıyla **DMAIC** çerçevesinde hazırlanmış uçtan uca bir vaka çalışmasıdır. Bir yönetici sunumu gibi kurgulandı: **İş Sorusu → Grafiksel Kanıt → Net Bulgu → Somut Aksiyon.**

> **📑 Yönetici Sunumu (16 Slayt):** [PDF Önizle (TR)](https://myslyurt.github.io/call-center-dmaic-pilot/docs/Call_Center_DMAIC_TR.pdf) · [PowerPoint İndir (TR)](docs/Call_Center_DMAIC_TR.pptx) · [English Deck (PDF)](https://myslyurt.github.io/call-center-dmaic-pilot/docs/Call_Center_DMAIC_EN.pdf) · [English Deck (PPTX)](docs/Call_Center_DMAIC_EN.pptx)

## 🎯 Yönetici Özeti

2021 Q1 dönemine ait **5.000 çağrı kaydı** (1 Ocak – 31 Mart 2021) üzerinden veri güvenilirliği incelenmiş, vardiya darboğazları çıkarılmış, yaygın operasyon varsayımları test edilmiş, yapay zeka hazırlığı dürüstçe ölçülmüş ve QA ekibine hazır dinleme listeleri teslim edilmiştir.

| Temel Metrik | Durum | 2021 Q1 Doğrulanmış Sonuç |
| :--- | :---: | :--- |
| **Toplam / Cevaplanan / Kaçan** | Kesin | **5.000** toplam · **4.054** cevaplanan (**%81,08**) · **946** kaçan (**%18,92**) |
| **Cevaplama Hızı (ASA)** | Kesin | Ort. **67,52 sn** · %10'u **114 sn+** bekliyor · %5'i **120 sn+** bekliyor |
| **Servis Seviyesi (80/20 Hedefi)** | Türetilmiş | `≤20 sn`: **%9,2** · `≤30 sn`: **%18,5** · `≤60 sn`: **%44,3** · `≤90 sn`: **%69,6** |
| **Müşteri Memnuniyeti (CSAT)** | Kesin | Ort. **3,40 / 5** · Memnun (`4–5`): **%49,9** · Memnuniyetsiz (`1–2`): **%20,1** (**417** adet `1 puan`) |
| **Çözüm Oranı (FCR Proxy)** | Proxy\* | **%89,9** (`3.646 / 4.054`) — *`Customer Id` olmadığı için tekrar aramaları görmez* |
| **Konuşma Süresi (AHT Proxy)** | Proxy\* | Ort. **224,92 sn** (`30–420 sn`) — *Hold (bekletme) ve ACW hariçtir* |
| **Shrinkage / Doluluk** | Eksik\* | *Uydurulmadı — WFM vardiya, mola, eğitim, izin ve temsilci durum logu gerekir* |

## 📂 Veri Seti Kaynağı ve Şeffaflık

* **Kaynak:** Halka açık **PwC Switzerland Virtual Case Experience — Call Center Dataset** ([`01 Call-Center-Dataset.xlsx`](https://github.com/globalsmile/Call-Center-Analysis/blob/main/01%20Call-Center-Dataset.xlsx)) — **5.000 çağrı, 10 sütun**, gerçek müşteri verisi içermez.
* **Gerçek mi, sentetik mi?** Bekleme (`10–125 sn`) ve konuşma sürelerinin (`30–420 sn`) düz dağılması ve çözülmemiş çağrılarda memnuniyetin düşmemesi, bu setin **simüle/sentetik bir eğitim veri seti** olduğunu göstermektedir.
* **Neden bu veri seti?** Gerçek kurumsal çağrı kayıtları KVKK/GDPR nedeniyle paylaşılamaz. Amaç yapay desenler uydurmak değil, **iyi bir Süpervizör/QA liderinin veriye nasıl şüpheci yaklaştığını, tuzaklardan nasıl kaçındığını ve nasıl doğru karar aldığını** göstermektir.

## 🧭 Yönetici Hikayesi: Soru → Grafiksel Kanıt → Aksiyon

### 🔍 1. Ham veriye güvenebilir miyiz ve 946 boş satır bir hata mı?

<p align="center"><img src="reports/figures/01_distribution_and_outliers.png" width="70%" alt="Dağılım ve Aykırı Değerler"></p>

> **💡 Bulgu:** **Hayır.** O **946 boş satırın (%18,92)** tamamı temsilciye ulaşmadan kapatan müşterilere ait (`Answered = N`). Bekleme ve konuşma süreleri ise simüle veriye özgü düz bir dağılımda ve **aykırı değer içermiyor**.
>
> **✅ Aksiyon:** Boşlukları `0` ile doldurup bekleme süresini olduğundan iyi göstermek yerine, kaçan çağrıları ayrı bir kuyruk görünümünde takip etmeliyiz.

### 📊 2. Bugün neredeyiz ve hangi konularda akran mentörlüğü gerekiyor?

<p align="center"><img src="reports/figures/02_executive_kpi_overview.png" width="70%" alt="Yönetici KPI Özeti"></p>

<p align="center"><img src="reports/figures/03_correlation_and_topic_heatmaps.png" width="70%" alt="Korelasyon ve Konu Isı Haritaları"></p>

> **💡 Bulgu:** Çağrıların **%81,1**'i cevaplanıyor, **%89,9**'u çözüldü olarak işaretleniyor ve ortalama memnuniyet **3,40 / 5** (**417** adet `1 puan`). Temel sayılar birbirini güçlü şekilde etkilemiyor.
>
> **✅ Aksiyon:** **Temsilci × Konu** matrisiyle destekleyici eşleştirmeler kurabiliriz—*Streaming*'de **Martha (`3,59`)** ile **Joe (`3,22`)**, *Teknik Destek*'te **Dan'ın (`3,60`)** yaklaşımı ekiple paylaşılabilir.

### 📅 3. Hangi hafta bozuldu ve en çok ne zaman çağrı kaçırıyoruz?

<p align="center"><img src="reports/figures/04_weekly_kpi_trends.png" width="70%" alt="Haftalık KPI Trendleri"></p>

<p align="center"><img src="reports/figures/06_day_hour_abandonment_heatmap.png" width="70%" alt="Gün Saat Kaçan Çağrı Isı Haritası"></p>

> **💡 Bulgu:** **15 Şubat** en zayıf tam hafta oldu (çözüm **%85,85**, CSAT **3,27**); **25 Ocak** ise en yoğun haftada (**434 çağrı**) en az çağrı kaçırılan (**%15,90**) dönemdi. Gerçek yoğunluk zirveleri **Pzt 14:00 (%28,6)**, **Perş 15:00 (%27,3)**, **Cum 15:00 (%27,1)** ve **Paz 12:00 (%25,8)**. *(18:00 saatindeki `%50` koyu kutular yalnızca 2'şer çağrıdan oluştuğu için karar dışıdır.)*
>
> **✅ Aksiyon:** Toplantı ve eğitimleri pik saatlerden çekmeli, 15 Şubat haftasını ise sistem/vardiya kesintisi açısından incelemeliyiz.

### ⏱️ 4. 80/20 hız standardına uyuyor muyuz ve kaçan çağrıların gizli yükü nedir?

<p align="center"><img src="reports/figures/12_sla_ladder_and_friction.png" width="70%" alt="SLA Merdiveni ve Sürtünme"></p>

<p align="center"><img src="reports/figures/15_shift_and_wave_effect.png" width="70%" alt="Vardiya ve Dalga Etkisi"></p>

> **💡 Bulgu:** Çağrıların sadece **%9,2**'si ilk **20 saniyede** cevaplanıyor ve haftalık karne hücrelerinin **35/36'sı `KIRMIZI`**—yani bu bireysel değil **sistemik bir kapasite sorunu**. Neredeyse **10 müşteriden 1'i (`%9,4`)** konuştuğundan uzun bekliyor (*Admin Support: %10,4*, *Payment: %10,1*) ve **Öğle (`12–14`)** en yüksek memnuniyetsizlik oranına (**%21,8**) sahip. Kaçan 946 çağrının sadece **%25**'i bir kez daha arasa **~236 gereksiz ek çağrı (~14,7 saat)** doğuyor.
>
> **✅ Aksiyon:** Öğle molalarını kademeli planlamalı, basit *Admin* ve *Ödeme* taleplerini self-servis / IVR kanallarına kaydırmalıyız.

### 🧪 5. +30 saniye ek süre çözümü artırır mı ve `Resolved` işareti memnuniyeti garantiler mi?

<p align="center"><img src="reports/figures/08_feature_engineering_insights.png" width="70%" alt="Feature Engineering Bulguları"></p>

<p align="center"><img src="reports/figures/10_talk_duration_vs_fcr.png" width="70%" alt="Konuşma Süresi vs FCR"></p>

<p align="center"><img src="reports/figures/11_fcr_vs_csat.png" width="70%" alt="FCR vs CSAT"></p>

> **💡 Bulgu:** **İkisine de hayır.** Konuşma süresini +30 sn uzatmak çözümü neredeyse hiç oynatmaz (`%89,94 → %89,99`, **+0,05 puan**) ama **~33,8 saat ekstra mesai** yaratır. Bu simüle veri setinde *Resolved* işaretlenen çağrılarla çözülmeyenler arasında da memnuniyet farkı yoktur.
>
> **✅ Aksiyon:** Konuşma süresi hedeflerini genel olarak gevşetmek yerine *Streaming* (**%88,4** çözüm) bilgi bankasını iyileştirmeli ve canlıda `Customer Id` ile gerçek tekrar aramayı ölçmeliyiz. *(Teknik not: `+30 sn` `p = 0.6647`; `Resolved vs. CSAT` `p = 0.8080`; 10 değişkenin 9'unda `p > 0.05`.)*

### 👥 6. Temsilciler arası fark disiplin sorunu mu yoksa koçluk fırsatı mı?

<p align="center"><img src="reports/figures/05_agent_performance_quadrant.png" width="70%" alt="Temsilci Performans Kadranı"></p>

<p align="center"><img src="reports/figures/14_agent_workload_and_csat_balance.png" width="70%" alt="İş Yükü ve CSAT Dengesi"></p>

> **💡 Bulgu:** Ekip çok dengeli bir bantta: çözüm oranı **%88,9–%90,6**, CSAT **3,33–3,47** ve çeyrek boyunca toplam konuşma yükü farkı yalnızca **4,0 saat** (**Jim: 34,0 saat**, **Stewart: 30,0 saat**). Kimseye adaletsiz yük binmiyor.
>
> **✅ Aksiyon:** Uyarı/ceza dili yerine destekleyici koçluğa odaklanmalıyız—**Martha (`+34,4 puan` Net Denge)** ve yüksek yüke rağmen güçlü kalan **Dan (`33,6 saat`, `+31,5 puan`)** iyi örnek; **Joe (`+25,8 puan`)** ile birebir dinleme öncelik olmalı.

### 🤖 7. Yapay zeka düşük puanı önceden bilebilir mi ve QA yarın sabah ilk neyi dinlemeli?

<p align="center"><img src="reports/figures/07_ml_roc_comparison.png" width="70%" alt="ML ROC Karşılaştırması"></p>

<p align="center"><img src="reports/figures/09_kmeans_call_archetypes.png" width="70%" alt="K-Means Çağrı Arketipleri"></p>

<p align="center"><img src="reports/figures/13_qa_red_flags.png" width="70%" alt="QA Kırmızı Bayraklar"></p>

> **💡 Bulgu:** Sadece temel çağrı kayıtlarıyla (bekleme süresi, saat, konu) düşük puanı önceden tahmin etmek mümkün değil—yapay zeka modelleri de bunu doğruladı. Ancak çağrıları davranışlarına göre grupladığımızda QA ekibinin **ilk dinlemesi gereken 754 öncelikli çağrı** (ort. **1,45/5 puan**) ve **126 kırmızı bayraklı çağrı** (*33 çok kısa kapatılan*, *93 uzun ama çözülemeyen*) net biçimde ayrıştı.
>
> **✅ Aksiyon:** Eksik verilerle yapay zeka alarmı kurup bütçe harcamak yerine, önce gerçek memnuniyet sinyallerini (*bekletme süresi, aktarım sayısı, tekrar arama, QA puanı ve konuşma tonu*) toplamalıyız. Bu sırada QA ekibi doğrudan `qa_red_flag_audit_list.csv` listesini dinlemeye başlayabilir.
>
> *(Teknik özet: 4 sınıflandırma modeli rastgele tahmin bandında kaldı — `Test ROC-AUC: 0.471–0.513`; `K-Means, k=4` triyaj segmentasyonu kullanıldı — `Silhouette: 0.275`.)*

## 🛡️ Control Fazı: Dengeli Karne & Veri Yönetişimi

* **Ölçüt Manipülasyonunu Önle (Goodhart Yasası):** Temsilcilere sadece hız veya `"Resolved"` işareti üzerinden prim vermeyin—bu, **33 erken kapatma** gibi riskleri doğurur. Her zaman **Dengeli Karne** (`Gerçek FCR + CSAT + QA Denetimi + AHT`) kullanın.
* **Gerçek FCR Hedefi (`~%78`):** 7–14 günlük tekrar aramaları kapsayan *gerçek* FCR için **%78+** güçlü bir hedeftir. Bu verideki **%89,9** yalnızca `Customer Id` olmayan bir göstergedir.
* **Canlı Operasyonda Eklenmesi Gerekenler:** `Customer Id`, `Hold Time`, `ACW`, `Transfer Sayısı`, `WFM Shrinkage`, `QA Rubrik Puanı` ve `Konuşma Duygu Analizi`.

## 📁 Proje Klasör Yapısı & Çalıştırma

```text
call-center-dmaic-pilot/
├── data/
│   ├── raw/df.xlsx                              # Orijinal veri seti
│   └── processed/
│       ├── call_center_answered_fe.csv          # Temizlenmiş & özellik üretilmiş çağrılar
│       ├── weekly_kpi_scorecard.csv             # Haftalık KPI raporu
│       ├── weekly_kpi_rag_control.csv           # Haftalık Kırmızı/Sarı/Yeşil alarm tablosu
│       ├── agent_performance_summary.csv        # Temsilci KPI özeti
│       ├── agent_workload_and_consistency.csv   # Konuşma saati, CSAT Std & Net Denge
│       └── qa_red_flag_audit_list.csv           # 126 öncelikli QA çağrısı
├── docs/
│   ├── Call_Center_DMAIC_TR.pdf                 # Türkçe yönetici sunumu (GitHub önizleme)
│   ├── Call_Center_DMAIC_TR.pptx                # Türkçe yönetici sunumu (düzenlenebilir)
│   ├── Call_Center_DMAIC_EN.pdf                 # İngilizce yönetici sunumu (GitHub önizleme)
│   └── Call_Center_DMAIC_EN.pptx                # İngilizce yönetici sunumu (düzenlenebilir)
├── notebooks/
│   └── dmaic_pilot_main.ipynb                   # 58 hücreli DMAIC notebook (0 hata)
├── reports/figures/                             # 15 yüksek çözünürlüklü (300 DPI) görsel
├── requirements.txt
├── README.md
└── README.tr.md
```

```bash
git clone https://github.com/myslyurt/call-center-dmaic-pilot.git
cd call-center-dmaic-pilot
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook notebooks/dmaic_pilot_main.ipynb
```

## 👤 Hazırlayan & İletişim

**Murat Yeşilyurt**  
- **LinkedIn:** [linkedin.com/in/yesilyurt-murat](https://www.linkedin.com/in/yesilyurt-murat)  
- **GitHub Repo:** [github.com/myslyurt/call-center-dmaic-pilot](https://github.com/myslyurt/call-center-dmaic-pilot)