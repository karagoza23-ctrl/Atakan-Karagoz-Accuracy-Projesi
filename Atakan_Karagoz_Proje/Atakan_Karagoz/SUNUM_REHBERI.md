# Sunum hazırlığı (5 dakika)
- 0–1 dk: VS Code terminalinde python main.py çalıştır, outputs klasörünü göster.
- 1–2 dk: Akış şemasını anlat; %1 pozitif sınıf, stratify, eğitim/test ayrımı.
- 2–5 dk: Sorular ve canlı değişiklik.

## Sorular
- Accuracy nedir? (TP+TN)/toplam.
- Precision nedir? TP/(TP+FP), pozitif tahminlerin doğruluğu.
- Recall nedir? TP/(TP+FN), gerçek sahte işlemlerin yakalanma oranı.
- F1 nedir? Precision ve recall harmonik ortalaması.
- class_weight ne yapar? Azınlık sınıfındaki hataları daha ağır cezalandırır; veri sayısını değiştirmez.
- stratify neden var? Eğitim ve testte sınıf oranını korur.
- random_state neden 42? Tekrarlanabilirlik; 42 özel bir matematiksel değer değildir.
- flip_y=0 neden? Rastgele etiket değişimini önleyerek tam %1 oranı korur.
- StandardScaler neden pipeline içinde? Ölçekleme eğitim verisinden öğrenilir; test sızıntısı önlenir.
- zero_division=0 neden? Pozitif tahmin yoksa precision için sıfır döndürür.
- Canlı değişiklik: class_weight='balanced' yerine None yaz. Recall düşebilir, accuracy artabilir; kesin sonucu çalıştırarak doğrula. Sonra eski ayarı geri getir ve tekrar çalıştır.
- weights=[0.95,0.05] yaparsan çoğunluk modeli yaklaşık %95 accuracy alır. Teslim çıktıları için eski ayarı geri yükle.

## GitHub ve LMS
GitHub Desktop ile yeni depo oluştur, bu klasördeki dosyaları ekle. Gerçek çalışma adımlarını en az iki güne yay: ilk gün veri ve temel model, metrikler, ağırlıklı model; ikinci gün grafik/rapor ve son doğrulama. En az 5 gerçek commit oluştur. Geçmişi yapay olarak değiştirme. Public veya hocayla paylaşılan private repo kullan. LMS'ye main.py, outputs içindeki dört dosya ve Proje_Raporu.pdf yükle. Sunumdan önce kendi ekran görüntünü veya kaydını al. Bu paket GitHub'a yüklenmiş değildir.
