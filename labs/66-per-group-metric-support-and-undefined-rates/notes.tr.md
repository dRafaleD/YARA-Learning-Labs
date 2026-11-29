# Gün 66 — Grup Metrik Desteği ve Tanımsız Oranlar

## Öğrenme hedefi

Pozitif tahmin yoksa precision, pozitif etiket yoksa recall tanımsızdır. Paydaları raporla ve makro ortalamada tanımsız değerleri açıkça dışarıda bırak.

## Çözümlü örnek

TP=0, FP=0, FN=3 grubunda precision tanımsız, recall sıfırdır; pozitif etiketsiz grupta recall tanımsızdır.

## Yerel uygulama

`evaluate.py` dosyasındaki sentetik örnekleri çalıştır. Önce sonucu tahmin et, ardından assertion sonuçlarıyla karşılaştır. Gerçek sistem, ağ bağlantısı veya kimlik bilgisi gerekmez.

## Tekrar soruları

1. Olumlu bir sonuca varmadan önce hangi değişmez koşul doğrulanmalı?
2. Örnekteki sınır durumunun sonucu nedir?
3. Bu model hangi sonuçları desteklemez?

## Mini görev

Uygun olduğu ölçüde boş girdi, tam sınır ve çelişkili girdi için birer örnek ekle. Çalıştırmadan önce beklenen sonucu yaz.

## Sınırlamalar

Bu bir eğitim modelidir; üretim güvenlik kontrolü değildir. Bilinmeyen sonuçları doğrulanmış negatiflerden ayır.
