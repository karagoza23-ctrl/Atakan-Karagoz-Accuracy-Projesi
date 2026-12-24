# Geliştirme notları
Bu notlar hazırlanan kodun doğrulanmış çalışma sonuçlarını açıklar; kendi denemelerini ayrıca ekle.
1. Sentetik veri üretiminde %1 pozitif sınıf ve flip_y=0 kullanıldı.
2. Çoğunluk modeli denendi ve %99 doğruluğa rağmen pozitif örnekleri yakalayamadığı görüldü.
3. Pozitif tahmin bulunmadığında precision tanımsız olduğundan zero_division=0 seçildi.
4. Sınıf dengesizliğini ele almak için class_weight='balanced' ile lojistik regresyon kullanıldı.
5. Ağırlıklı modelin 23 pozitif örneği yakaladığı, ancak yanlış alarmların arttığı görüldü.
6. Tekrarlanabilirlik için random_state=42 seçildi ve sonuçlar CSV ile PNG dosyalarına yazıldı.
