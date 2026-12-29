<p align="right">
  <strong>🌐 Dil:</strong> <a href="README.md">🇬🇧 English</a> | <strong>🇹🇷 Türkçe</strong>
</p>

# 📞 Çağrı Merkezi Operasyon, Kalite (QA) ve Temsilci Performans Optimizasyonu (DMAIC)

<p>
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/%C3%87er%C3%A7eve-DMAIC-2f855a" alt="Çerçeve DMAIC">
  <img src="https://img.shields.io/badge/ML-Scikit--Learn%20%7C%20XGBoost-F7931E" alt="ML Scikit-Learn XGBoost">
  <img src="https://img.shields.io/badge/Notebook-0%20Hata%20%7C%2015%20G%C3%B6rsel-2b6cb0" alt="Notebook 0 Hata 15 Görsel">
</p>

Bir **Çağrı Merkezi Süpervizörü ve Kalite Güvence (QA) Lideri** bakış açısıyla hazırlanmış uçtan uca **DMAIC** (Define, Measure, Analyze, Improve, Control) veri bilimi ve operasyonel analitik portfolyo çalışmasıdır. Her adım **`Soru → Grafiksel Kanıt → Doğrulanmış Cevap → Operasyonel Aksiyon`** akışıyla kurgulandığı için hem teknik ekipler hem de teknik olmayan karar vericiler (İK, Operasyon Yöneticileri, QA Liderleri) hikayeyi zahmetsizce okuyabilir.

---

## 🎯 Yönetici Özeti
2021 Q1 dönemine ait **5.000 çağrı kaydı** (1 Ocak – 31 Mart 2021) üzerinden veri sağlığı denetimi, haftalık RAG alarm tablosu, WFM yoğunluk ısı haritaları, operasyonel hipotez testleri, sızıntısız makine öğrenmesi modelleri ve **K-Means QA önceliklendirme listeleri** oluşturulmuştur.

| Temel Metrik | Durum | 2021 Q1 Doğrulanmış Sonuç |
| :--- | :---: | :--- |
| **Toplam / Cevaplanan / Kaçan** | Kesin | **5.000** toplam · **4.054** cevaplanan (**%81,08**) · **946** kaçan (**%18,92**) |
| **ASA (Cevaplama Hızı)** | Kesin | Ortalama **67,52 sn** · Medyan **68,00 sn** · P90 **114,0 sn** · P95 **120,0 sn** |
| **Sektör SLA Merdiveni (80/20)** | Türetilmiş | `≤20 sn`: **%9,2** · `≤30 sn`: **%18,5** · `≤60 sn`: **%44,3** · `≤90 sn`: **%69,6** |
| **CSAT (1–5) & Net Denge** | Kesin | Ortalama **3,40** · Top-2 Box (`4–5`): **%49,9** · Low-CSAT (`1–2`): **%20,1** (**417** adet `1 puan`) |
| **Çözüm Oranı (FCR Proxy)** | Proxy* | **%89,9** (`3.646 / 4.054`) — *`Customer Id` olmadığı için tekrar aramaları görmez* |
| **Konuşma Süresi (AHT Proxy)** | Proxy* | Ortalama **224,92 sn** (`30–420 sn`) — *Hold (bekletme) ve ACW hariçtir* |
| **Shrinkage / Occupancy** | Eksik* | *Uydurulmadı — WFM vardiya, mola, eğitim, devamsızlık ve temsilci durum logu gerektirir* |

---

## 📂 Veri Seti Kaynağı ve Sentetik Doğası
- **Kaynak:** Halka açık **PwC Switzerland Virtual Case Experience — Call Center Dataset** ([`01 Call-Center-Dataset.xlsx`](https://github.com/globalsmile/Call-Center-Analysis/blob/main/01%20Call-Center-Dataset.xlsx)) veri seti olup **1 Ocak – 31 Mart 2021** dönemine ait **5.000 çağrı kaydı ve 10 sütundan** oluşur (gerçek müşteri/kişisel veri içermez).
- **Gerçek mi, sentetik mi?** Bekleme sürelerinin (`10–125 sn`, `Skew = 0.01`) ve konuşma sürelerinin (`30–420 sn`, `Skew = -0.02`) düzgün (uniform) dağılması ile `CSAT`–`Resolved` ilişkisinin anlamsız çıkması (`p = 0.8080`), bu setin **simüle/sentetik bir eğitim veri seti** olduğunu göstermektedir.
- **Neden bu veri seti seçildi?** Gerçek kurumsal çağrı merkezi verileri KVKK/GDPR nedeniyle paylaşılamaz. Bu çalışmanın amacı sentetik veriden yapay korelasyonlar üretmek değil; **uçtan uca DMAIC metodolojisini, veriye şüpheci yaklaşımı, sızıntısız ML disiplinini ve Supervisor/QA karar alma becerisini** kanıtlamaktır.

---

## 🧭 Neden-Sonuç Hikayesi: Soru → Grafiksel Kanıt → Aksiyon

### 1. Veri sağlıklı mı ve 946 boş değer bir hata mı?

<p align="center"><img src="reports/figures/01_distribution_and_outliers.png" width="95%" alt="reports/figures/01_distribution_and_outliers.png"></p>

- **Cevap:** **Hayır.** **946 boş değerin (%18,92)** tamamı **cevaplanmadan kapanan (`Answered = N`) çağrılardır**. Bekleme (`10–125 sn`, `Skew = 0.01`) ve konuşma süreleri (`30–420 sn`, `Skew = -0.02`) simüle/sentetik veri setine özgü düzgün dağılım gösterir.
- **Aksiyon:** `fillna(0)` ile metrikler bozulmadı; boş değerler operasyonel gerçek olarak ayrı korundu (`df1` / `df_answered`).

### 2. Genel tablo nedir ve metrikler birbirini etkiliyor mu?

<p align="center"><img src="reports/figures/02_executive_kpi_overview.png" width="95%" alt="reports/figures/02_executive_kpi_overview.png"></p>

<p align="center"><img src="reports/figures/03_correlation_and_topic_heatmaps.png" width="95%" alt="reports/figures/03_correlation_and_topic_heatmaps.png"></p>

- **Cevap:** Cevaplama **%81,1**, çözüm (FCR proxy) **%89,9**, ortalama CSAT **3,40** (**417** adet `1 puan`). Bağımsız tüm metrik çiftlerinde Spearman korelasyonu sıfıra yakın (`-0.03` ile `+0.01`). *(`-0.86` değeri `SLA_60s_Flag` doğrudan `Speed of answer`'dan türetildiği içindir.)*
- **Aksiyon:** **Agent × Topic CSAT** matrisiyle konu bazlı akran mentörlüğü eşleştirmeleri çıkarıldı (`Streaming`: *Martha `3,59`* → *Joe `3,22`*; `Tech Support`: *Dan `3,60`*; `Contract`: *Diane `3,49`*).

### 3. Hangi hafta bozuldu ve en çok ne zaman çağrı kaçırıyoruz?

<p align="center"><img src="reports/figures/04_weekly_kpi_trends.png" width="95%" alt="reports/figures/04_weekly_kpi_trends.png"></p>

<p align="center"><img src="reports/figures/06_day_hour_abandonment_heatmap.png" width="95%" alt="reports/figures/06_day_hour_abandonment_heatmap.png"></p>

- **Cevap:** **`2021-02-15`** haftasında sert düşüş (**%85,85** çözüm, **3,27** CSAT); **`2021-01-25`** en yüksek hacimde (**434** çağrı) en düşük kaçan çağrı (**%15,90**). Gündüz zirveleri: **Pzt 14:00 (%28,6)**, **Perş 15:00 (%27,3)**, **Cum 15:00 (%27,1)**, **Paz 12:00 (%25,8)**. *(`18:00` `%50` kutuları sadece `n=2` çağrıdır.)*
- **Aksiyon:** Eğitim ve toplantılar pik saatlerden çekilmeli, `18:00` küçük örneklemi karar dışı bırakılmalı ve `2021-02-15` haftası kök neden incelemesine alınmalı.

### 4. Kuyruk 80/20 SLA standardında mı ve kaçan çağrıların gizli yükü nedir?

<p align="center"><img src="reports/figures/12_sla_ladder_and_friction.png" width="95%" alt="reports/figures/12_sla_ladder_and_friction.png"></p>

<p align="center"><img src="reports/figures/15_shift_and_wave_effect.png" width="95%" alt="reports/figures/15_shift_and_wave_effect.png"></p>

- **Cevap:** **Hayır.** `≤20 sn` SLA sadece **%9,2** (36 haftalık RAG hücresinin **35'i `RED`**); müşterilerin **%9,4'ü** konuştuğundan uzun bekliyor (`Admin Support %10,4`, `Payment %10,1`). Öğle kuşağı (`12–14`) en yüksek Low-CSAT'a (**%21,8**) sahip. **%25** tekrar arama varsayımıyla 946 kaçan çağrı **~236 gereksiz tekrar çağrı (~14,7 saat)**; **%40** ile **~378 çağrı (~23,6 saat)** yaratıyor.
- **Aksiyon:** Öğle mola dengesi yenilenmeli; `Admin Support` ve `Payment related` self-servise/IVR'a yönlendirilmeli.

### 5. Türetilen özellikler CSAT'ı ayırıyor mu, +30 sn FCR'ı artırır mı ve CSAT FCR'a bağlı mı?

<p align="center"><img src="reports/figures/08_feature_engineering_insights.png" width="95%" alt="reports/figures/08_feature_engineering_insights.png"></p>

<p align="center"><img src="reports/figures/10_talk_duration_vs_fcr.png" width="95%" alt="reports/figures/10_talk_duration_vs_fcr.png"></p>

<p align="center"><img src="reports/figures/11_fcr_vs_csat.png" width="95%" alt="reports/figures/11_fcr_vs_csat.png"></p>

- **Cevap:** **Hayır.** Bekleme grupları (`≤30 sn`: `3,43` vs `>90 sn`: `3,43`) ve `Wait-to-Talk` oranı (`~0,30`) belirgin fark yaratmıyor; test edilen **10 değişkenin 9'u `p > 0.05`**. Konuşma süresini `225 sn → 255 sn (+30 sn)` uzatmak çözümü sadece **`+0,05` puan (`p = 0.6647`)** oynatır ama **~33,8 saat ek mesai** yakar. `Resolved = Y` ve `N` arasında CSAT farkı yoktur (**`p = 0.8080`**).
- **Aksiyon:** AHT hedefleri genel olarak gevşetilmemeli; canlıda `Customer Id` ile gerçek tekrar arama FCR'ı takip edilmeli ve `Streaming` (`%88,4`) bilgi bankası güncellenmeli.

### 6. Temsilciler arası fark disiplin sorunu mu yoksa koçluk fırsatı mı?

<p align="center"><img src="reports/figures/05_agent_performance_quadrant.png" width="95%" alt="reports/figures/05_agent_performance_quadrant.png"></p>

<p align="center"><img src="reports/figures/14_agent_workload_and_csat_balance.png" width="95%" alt="reports/figures/14_agent_workload_and_csat_balance.png"></p>

- **Cevap:** **Çok dar bant (`p = 0.85`).** Çözüm **%88,9–%90,6**, CSAT **3,33–3,47** ve çeyreklik iş yükü farkı yalnızca **4,0 saat** (`30,0–34,0 saat`).
- **Aksiyon:** Ceza yerine hedefli koçluk uygulanmalı (*Joe* `+25,8 puan` Net Denge, *Martha* `+34,4 puan`, *Dan* `33,6` saatte `+31,5 puan`).

### 7. ML ile düşük CSAT tahmin edilebilir mi ve QA ilk neyi dinlemeli?

<p align="center"><img src="reports/figures/07_ml_roc_comparison.png" width="95%" alt="reports/figures/07_ml_roc_comparison.png"></p>

<p align="center"><img src="reports/figures/09_kmeans_call_archetypes.png" width="95%" alt="reports/figures/09_kmeans_call_archetypes.png"></p>

<p align="center"><img src="reports/figures/13_qa_red_flags.png" width="95%" alt="reports/figures/13_qa_red_flags.png"></p>

| Model (Hedef: `Is_Low_CSAT`) | 5-Fold CV AUC (Ort ± Std) | Holdout Test AUC | Test Precision | Test Recall | Test F1 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Decision Tree** | `0.50 ± 0.03` | `0.471` | `0.19` | `0.71` | `0.30` |
| **Random Forest** | `0.50 ± 0.04` | `0.504` | `0.21` | `0.17` | `0.19` |
| **Logistic Regression** | `0.49 ± 0.03` | `0.498` | `0.20` | `0.49` | `0.29` |
| **XGBoost** | `0.48 ± 0.03` | `0.513` | `0.21` | `0.42` | `0.28` |

- **Cevap:** 4 sınıflandırma modeli rastgele tahmin bandında (**`Test ROC-AUC: 0.471–0.513`**). Buna karşılık **K-Means (`k=4`, `Silhouette = 0.275`)**, **`754` Öncelikli QA Dinleme çağrısını (%18,6, ort. `1,45` CSAT)**; kural tabanlı tarama ise **`126` kırmızı bayraklı çağrıyı** (**`33`** Erken Kapatma + **`93`** Uzun Çözümsüz) ayrıştırdı.
- **Aksiyon:** Mevcut loglarla AI alarmı **canlıya alınmamalı**; önce `Hold`, `ACW`, `Transfer`, `Customer Id`, `QA` ve `Duygu Analizi` toplanmalı. Bu sırada `qa_red_flag_audit_list.csv` listesi dinlenmeli.

---

## 🛡️ Control Fazı: Dengeli Karne (Balanced Scorecard) & Veri Yönetişimi
- **Goodhart Yasası Önlemi:** Temsilcilere yalnızca AHT veya `Resolved = Y` üzerinden hedef verilmemeli (bu, **33 Erken Kapatma** gibi manipülasyon risklerini tetikler). Her zaman **Dengeli Karne** (`Gerçek FCR + CSAT + QA Rubriği + AHT`) kullanılmalıdır.
- **Gerçek FCR Hedefi (`~%78`) vs. Proxy (`~%90`):** Gerçek FCR için **%78+** güçlü bir tabandır; ancak bu verideki **%89,9** `Resolved` oranı tekrar aramaları görmediği için şişkindir.
- **Canlı Operasyon İçin Gerekli Ek Veriler:** `Customer Id` (tekrar arama), `Hold Time` & `ACW` (gerçek AHT), `Transfer Sayısı`, `WFM Shrinkage/Vardiya`, `QA Rubrik Puanı` ve `Konuşma Duygu Analizi (Sentiment)`.

---

## 📁 Proje Klasör Yapısı & Çalıştırma
```text
call-center-dmaic-pilot/
├── data/
│   ├── raw/
│   │   └── df.xlsx                              # Orijinal PwC Switzerland veri seti
│   └── processed/
│       ├── call_center_answered_fe.csv          # Temizlenmiş & özellik üretilmiş çağrılar
│       ├── weekly_kpi_scorecard.csv             # Haftalık operasyonel KPI tablosu
│       ├── weekly_kpi_rag_control.csv           # Haftalık Kırmızı/Sarı/Yeşil alarm tablosu
│       ├── agent_performance_summary.csv        # Temsilci KPI özeti
│       ├── agent_workload_and_consistency.csv   # Konuşma saati, CSAT Std & Net Denge
│       └── qa_red_flag_audit_list.csv           # 126 öncelikli QA dinleme çağrısı
├── notebooks/
│   └── dmaic_pilot_main.ipynb      # 58 hücreli eksiksiz DMAIC notebook (0 hata)
├── reports/figures/                             # 15 adet yüksek çözünürlüklü (300 DPI) grafik
├── requirements.txt
├── README.md                                    # İngilizce dokümantasyon
└── README.tr.md                                 # Türkçe dokümantasyon
```

```bash
git clone <repo-adresiniz>
cd call-center-dmaic-pilot
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook notebooks/dmaic_pilot_main.ipynb
```