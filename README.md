AI-Assisted Fraud Detection System

Python + Machine Learning + Isolation Forest + Random Forest Ensemble

Bu proje, sahtekarlık tespitini (Fraud Detection) hem supervised hem de unsupervised yöntemleri birleştirerek yapan gelişmiş bir AI destekli veri analitiği sistemi sunar.
Gerçek dünyadaki dolandırıcılık analizlerinde kullanılan en güçlü yaklaşımlardan biri olan Hybrid Ensemble Fraud Detection tekniği kullanılmıştır.


models/ -> eğitimden çıkan modeller


scaler.joblib -> öznitelik ölçeklendirme modeli


rf_model.joblib -> eğitilmiş random forest sınıflandırıcı


iso_model.joblib -> isolation forest anomalilik tespit modeli


inference/inference_wrapper.py -> tek satırla tahmin yapılmasını sağlayan inference pipeline



            

🚀 Proje Özeti

✔ Gerçek zamanlı anomaly + supervised tahmini birleştirir

✔ Hybrid Ensemble Score üretir

✔ Random Forest + Isolation Forest kullanır

✔ Çok düşük fraud oranlarında bile yüksek AUC, Precision, Recall, F1 verir

✔ Kolayca başka projelere entegre edilebilir

✔ Ek API veya ETL pipeline geliştirmeye uygundur





🔍 Özellikler

-Ölçeklendirme otomatik yapılır

-Model skorlarını birleştirir

-JSON benzeri tek satır input ile çalışır

-Fraud skorunu 0–1 arasında döndürür

-“Fraud mı değil mi?” sonucunu verir

-Hızlı inference (milisaniyeler)

-Üretim sistemlerine kolay entegre edilebilir





🧪 Model Eğitim Notları
Bu repo yalnızca inference kısmını içerir.    
Eğitim işlemi Python ortamında gerçekleştirilmiştir ve:    

5000 işlem    

%1 fraud oranı    

Random Forest + Isolation Forest    

Best-F1 threshold selection    

sonucunda AUC = 1.00 ve Precision = Recall = F1 = 1.00 elde edilmiştir.    





⚙ API veya Microservice Entegrasyonu    

Bu fraud sistemi aşağıdaki ortamlara kolayca entegre edilebilir:    

FastAPI    

Flask    

Node.js API    

.NET Core Web API    

Microservice (Docker/Kubernetes)    

Event-driven Kafka pipeline    

Batch ETL sistemleri    






📌 Gelecek Geliştirme İmkanları    

Eklenebilecek özellikler:    

LSTM tabanlı zaman serisi fraud modeli    

Gradient Boosting / XGBoost ensembleri    

AutoML destekli threshold tuning    

Real-time streaming (Kafka)    

Feature engineering pipeline    

Grafana dashboard entegrasyonu    


