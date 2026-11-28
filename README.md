# AI-Assisted Fraud Detection System

Random Forest ve Isolation Forest skorlarını ağırlıklı olarak birleştiren Python tahmin örneği.

> **Güvenlik uyarısı:** `joblib` dosyaları yüklenirken içlerindeki kod çalışabilir. Kaynağına güvenmediğiniz `.joblib` dosyalarını yüklemeyin. Gerekirse yalıtılmış bir ortam kullanın.

## Depodaki dosyalar

| Dosya | İçerik |
| --- | --- |
| `inference_wrapper.py` | Modelleri yükler ve skorları birleştirir |
| `scaler.joblib` | Özellik ölçekleyici |
| `rf_model.joblib` | Random Forest modeli |
| `iso_model.joblib` | Isolation Forest modeli |

## Nasıl çalışır?

`score_transaction(df)` fonksiyonu:

1. Girdiyi `scaler` ile ölçekler.
2. Random Forest'tan pozitif sınıf olasılığını alır.
3. Isolation Forest skorlarını, aynı çağrıda verilen satırlar arasında 0–1 aralığına ölçekler.
4. Skorları birleştirir:

```text
ensemble = 0.7 × random_forest + 0.3 × isolation_forest
```

Fonksiyon sırasıyla `ensemble`, `rf_probs` ve `iso_scores` değerlerini döndürür. Kodda sabit bir karar eşiği yoktur; skoru "fraud" ya da "normal" olarak sınıflandırmaz.

## Kullanım

```bash
pip install numpy pandas scikit-learn joblib
```

Kod model dosyalarını çalışma klasöründe arar. Bu yüzden depo kökünde çalıştırın:

```python
from inference_wrapper import score_transaction

# df, modelin eğitiminde kullanılan sütunları aynı sırayla içeren bir pandas DataFrame olmalıdır.
ensemble, rf_probs, iso_scores = score_transaction(df)
```

## Sınırlar

- Eğitim kodu, eğitim verisi, özellik listesi ve değerlendirme sonuçları depoda yer almaz. Modeller bu depodan yeniden üretilemez ve başarıları doğrulanamaz.
- Modellerin hangi kütüphane sürümleriyle kaydedildiği belirtilmemiştir. Farklı bir `scikit-learn` sürümünde yükleme hatası veya farklı sonuç görülebilir.
- Isolation Forest skoru aynı çağrıdaki satırlara göre ölçeklenir. Aynı işlem farklı gruplarda farklı skor alabilir; tek satır verildiğinde bu skor 0 olur.
- Bu depo bir öğrenme örneğidir. Gerçek ödeme veya dolandırıcılık kararlarında kullanılmamalıdır.

## Geliştirici

İbrahim Olcayto Akbudak

## Lisans

MIT License
