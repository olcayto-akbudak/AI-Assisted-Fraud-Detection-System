
# 🧠 AI-Assisted Fraud Detection System

### *Python + Machine Learning + Isolation Forest + Random Forest Ensemble*

Bu proje, sahtekarlık tespitini (Fraud Detection) hem **supervised** hem de **unsupervised** yöntemleri birleştirerek yapan gelişmiş bir **AI destekli veri analitiği sistemi** sunar.
Gerçek dünyadaki dolandırıcılık analizlerinde kullanılan en güçlü yaklaşımlardan biri olan **Hybrid Ensemble Fraud Detection** tekniği kullanılmıştır.

## 📁 Repository Yapısı

```
ai-fraud-detection/
│
├── models/
│   ├── scaler.joblib
│   ├── rf_model.joblib
│   ├── iso_model.joblib
│
├── inference/
│   └── inference_wrapper.py
│
└── README.md
```

# 🚀 Proje Özeti

Bu sistem şunları yapar:

✔ **Gerçek zamanlı anomaly + supervised tahmini birleştirir**
✔ **Hybrid Ensemble Score** üretir
✔ **Random Forest + Isolation Forest** kullanır
✔ Çok düşük fraud oranlarında bile **yüksek AUC, Precision, Recall, F1** verir
✔ Kolayca başka projelere entegre edilebilir
✔ Ek API veya ETL pipeline geliştirmeye uygundur

# 📌 Kullanılan Teknikler

| Model türü                 | Açıklama                                |
| -------------------------- | --------------------------------------- |
| **Random Forest**          | Supervised fraud tespiti için ana model |
| **Isolation Forest**       | Unsupervised anomaly detector           |
| **Weighted Ensemble**      | Final skor = RF(%) + ISO(%)             |
| **StandardScaler**         | Feature scaling                         |
| **Threshold Optimization** | En iyi F1 eşiği bulunur                 |

# 🔍 Özellikler

* Ölçeklendirme otomatik yapılır
* Model skorlarını birleştirir
* JSON formatında input alır
* Fraud skorunu 0–1 arasında döndürür
* “Fraud / Not Fraud” tahmini verir
* Milisaniye seviyesinde inference
* API veya microservice entegrasyonuna hazır

# 🛠 Gereksinimler

```bash
pip install scikit-learn joblib numpy pandas
```

# 📥 Modeller Nasıl Kullanılır?

## 1. Inference Wrapper’ı import et

```python
from inference.inference_wrapper import FraudModel

model = FraudModel()
```

## 2. Yeni işlem verisini modele ver

```python
sample = {
    "amount": 1200,
    "oldbalanceOrg": 3400,
    "newbalanceOrig": 2200,
    "oldbalanceDest": 0,
    "newbalanceDest": 1200,
    "type": 4
}
```

## 3. Tahmin Al

```python
result = model.predict_transaction(sample)
print(result)
```

### ✔ Örnek Çıktı:

```json
{
  "rf_score": 0.88,
  "iso_score": 0.72,
  "ensemble_score": 0.80,
  "fraud_prediction": 1
}
```

# 📊 Ensemble Mantığı

```
final_score = (rf_score * 0.65) + (iso_score * 0.35)
prediction = 1 if final_score >= threshold else 0
```

# 🧪 Model Eğitim Notları

* 5000 işlem
* %1 fraud
* AUC = 1.00
* F1 = 1.00

# 👤 Geliştirici

**İbrahim Olcayto Akbudak – AI Supported Data Analyst**

# 📄 Lisans

MIT License


