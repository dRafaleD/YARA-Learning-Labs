# Gün 68 — Eşleştirilmiş Tespit Regresyon Metrikleri

## Kavram

İki kural sürümünü aynı etiketli sentetik örnek kimliklerinde karşılaştır. Toplam doğruluk birbirini dengeleyen iyileşme ve gerilemeleri gizleyebilir. Eksik veya eşleşmeyen veri kümelerini reddet; lab gerçek YARA taraması değil sonuç modelidir.

## Çözümlü örnek

a pozitif, b negatif; eski kural a'yı kaçırıyor, yeni kural ikisini de tespit ediyor. a iyileşir, b geriler, doğruluk %50 kalır.

## Yerel uygulama

1. [Uygulama kodunu](lab.py) oku; örneğin sonucunu tahmin et.
2. Bu klasörde çalıştır:

```sh
python -m unittest -v test_lab.py
```

3. [Regresyon testlerini](test_lab.py) incele ve her sınır durumunu belirle.
4. Bir sentetik girdiyi değiştir; beklenen ve gözlenen sonucu karşılaştır.

## Mini görev

Yanlış negatif ve yanlış pozitif regresyonlarını ayırıp sayılarını raporla.

## Tekrar soruları

- Sonuç hangi varsayımlara dayanıyor?
- Hangi sınır durumu kararı değiştirir?
- Bu model gerçek bir sistem hakkında neyi kanıtlamaz?

Sadece sentetik yerel veriler kullan; dış servis gerekmez.

[🇬🇧 English](notes.md)
