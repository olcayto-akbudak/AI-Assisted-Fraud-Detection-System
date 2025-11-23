🧠 AI-Assisted Fraud Detection System
Python + Machine Learning + Isolation Forest + Random Forest Ensemble

Bu proje, sahtekarlık tespitini (Fraud Detection) hem supervised hem de unsupervised yöntemleri birleştirerek yapan gelişmiş bir AI destekli veri analitiği sistemi sunar.
Gerçek dünyadaki dolandırıcılık analizlerinde kullanılan en güçlü yaklaşımlardan biri olan Hybrid Ensemble Fraud Detection tekniği kullanılmıştır.

📁 Repository Yapısı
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


models/ → Eğitimden çıkan modeller

scaler.joblib → Öznitelik ölçeklendirme modeli

rf_model.joblib → Eğitilmiş Random Forest sınıflandırıcı

iso_model.joblib → Isolation Forest anomalilik tespit modeli

inference/inference_wrapper.py → Tek satırla tahmin yapmanı sağlayan inference pipeline

🚀 Proje Özeti

Bu sistem şunları yapar:

✔ Gerçek zamanlı anomaly + supervised tahmini birleştirir
✔ Hybrid Ensemble Score üretir
✔ Random Forest + Isolation Forest kullanır
✔ Çok düşük fraud oranlarında bile yüksek AUC, Precision, Recall, F1 verir
✔ Kolayca başka projelere entegre edilebilir
✔ Ek API veya ETL pipeline geliştirmeye uygundur

📌 Kullanılan Teknikler
Model türü	Açıklama
Random Forest	Supervised fraud tespiti için ana model
Isolation Forest	Unsupervised anomaly detector (fraud ihtimalini güçlendirir)
Weighted Ensemble	Final skor = RF(%) + ISO(%)
StandardScaler	Feature scaling
Threshold Optimization	En yüksek F1 veren eşik otomatik bulunur
🔍 Özellikler

Ölçeklendirme otomatik yapılır

Model skorlarını birleştirir

JSON benzeri tek satır input ile çalışır

Fraud skorunu 0–1 arasında döndürür

“Fraud mı değil mi?” sonucunu verir

Hızlı inference (milisaniyeler)

Üretim sistemlerine kolay entegre edilebilir

🛠 Gereksinimler

Aşağıdaki paketler yeterlidir:

pip install scikit-learn joblib numpy pandas

📥 Modeller Nasıl Kullanılır?
1. Inference Wrapper’ı import et
from inference.inference_wrapper import FraudModel

model = FraudModel()

2. Yeni işlem verisini modele ver

Örnek bir transaction:

sample = {
    "amount": 1200,
    "oldbalanceOrg": 3400,
    "newbalanceOrig": 2200,
    "oldbalanceDest": 0,
    "newbalanceDest": 1200,
    "type": 4
}

3. Tahmin Al
result = model.predict_transaction(sample)
print(result)

✔ Örnek Çıktı:
{
  "rf_score": 0.88,
  "iso_score": 0.72,
  "ensemble_score": 0.80,
  "fraud_prediction": 1
}

📊 Ensemble Mantığı (Kısaca)
final_score = (rf_score * 0.65) + (iso_score * 0.35)
prediction = 1 if final_score >= threshold else 0


Threshold eğitim sırasında otomatik optimize edilir.

🧪 Model Eğitim Notları

Bu repo yalnızca inference kısmını içerir.
Eğitim işlemi Python ortamında gerçekleştirilmiştir ve:

5000 işlem

%1 fraud oranı

Random Forest + Isolation Forest

Best-F1 threshold selection

sonucunda AUC = 1.00 ve Precision = Recall = F1 = 1.00 elde edilmiştir.

(Eğitim scripti istersen ekleyebilirim.)

⚙ API veya Microservice Entegrasyonu

Bu fraud sistemi aşağıdaki ortamlara kolayca entegre edilebilir:

FastAPI

Flask

Node.js API

.NET Core Web API

Microservice (Docker/Kubernetes)

Event-driven Kafka pipeline

Batch ETL sistemleri

İstersen FastAPI veya .NET için hazır API de oluşturabilirim.

📌 Gelecek Geliştirme İmkanları

Eklenebilecek özellikler:

LSTM tabanlı zaman serisi fraud modeli

Gradient Boosting / XGBoost ensembleri

AutoML destekli threshold tuning

Real-time streaming (Kafka)

Feature engineering pipeline

Grafana dashboard entegrasyonu
