# Gün 67 — Recall Güven Aralığı ve Küçük Korpuslar

## Temel kavram

Eşit recall tahminleri farklı belirsizlik taşıyabilir. Wilson aralığı bağımsız Bernoulli gözlemleri varsayar; kopyalar ve yanlı korpus yorumun geçerliliğini bozar. Pozitif etiket yoksa recall tanımsızdır.

## Çözümlü örnek

2/2 ve 200/200 recall=1; %95 Wilson alt sınırları yaklaşık 0,34 ve 0,98.

## Yerel uygulama

```sh
python evaluate.py
python -m unittest -v test_lab.py
```

[Uygulama](evaluate.py) ve [regresyon testlerini](test_lab.py) incele. Çalıştırmadan önce negatif ve sınır durumlarının sonucunu tahmin et.

## Mini görev

8/10 ve 80/100 sonuçlarını karşılaştır; örnek bağımlılığının etkisini tartış.

## Sınırlamalar

Yalnızca sentetik verileri kullan. Varsayımları ve bilinmeyen sonuçları ayrı kaydet; bu model üretim kontrolü değildir.
