# Doğruluk (Accuracy) Tuzağı Gösterimi
Atakan Karagöz | BGP 215 | Öğr. Gör. Mesude Ömer

## Problem ve veri kaynağı
%1 sahte işlem içeren dengesiz veride accuracy metriğinin yanıltıcı olabileceğini göstermek. 10.000 sentetik örnek, 10 özellik, gerçek kişi verisi yok. Kaynak: [scikit-learn make_classification](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.make_classification.html).

## Çalıştırma
Python 3.11 veya 3.12 ile VS Code terminalinde:
```sh
python -m pip install -r requirements.txt
python main.py
```
Çıktılar outputs klasörüne yazılır. Eğitim/test oranı %70/%30, stratify ile sınıf oranı korunur. StandardScaler yalnızca eğitim verisine fit edilir. class_weight='balanced' azınlık sınıfının hatalarına daha fazla ağırlık verir.

## Sonuçlar (test kümesi)
| Model | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| Çoğunluk | 0.9900 | 0 | 0 | 0 |
| Lojistik balanced | 0.8657 | 0.0549 | 0.7667 | 0.1024 |

![Çoğunluk](outputs/confusion_1.png)
![Ağırlıklı](outputs/confusion_2.png)

## Sınırlılıklar
- Sentetik veri gerçek dolandırıcılık örüntülerini temsil etmeyebilir.
- Testte yalnızca 30 pozitif örnek vardır; sonuçlar farklı bölmelerde değişebilir.
- Ağırlıklı model çok sayıda yanlış alarm üretir; eşik optimizasyonu yapılmamıştır.
- Tek rastgele tohum ve tek eğitim/test bölmesi kullanılmıştır.

## Akış şeması
![Akış](akis_semasi.png)
