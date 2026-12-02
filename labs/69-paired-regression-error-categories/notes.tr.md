# Gün 69 — Eşleştirilmiş Regresyonda Hata Sınıfları

## Kavram

Eşleştirilmiş sentetik tespit sonuçlarını karşılaştır; değişiklikleri düzeltilen yanlış negatif, düzeltilen yanlış pozitif, yeni yanlış negatif ve yeni yanlış pozitif olarak ayır. Aynı toplam doğruluk hata türündeki değişimleri gizleyebilir. Altı grup etiketli korpusu bölümlere ayırır; sonuç etiket kalitesine bağlıdır ve YARA çalıştırmaz.

## Çözümlü örnek

Pozitif a için false→true: fixed_fn. Negatif b için false→true: new_fp. Doğruluk değişmez ama hata profili değişir.

## Yerel uygulama

[Uygulamayı](lab.py) oku ve örnek sonucu tahmin et.

```sh
python -m unittest -v test_lab.py
```

[Testlerde](test_lab.py) bir sınır durumunu değiştir ve sonucu kaydet.

## Mini görev

Altı zararsız metin örneği ve elle etiketlenmiş sonuç kullan. Önce/sonra karışıklık matrisi oluştur ve savunma amaçlı yayın kararında önemli hata kategorilerini açıkla.

## Tekrar

- Hangi varsayımlar kullanılıyor?
- Hangi durumda sonuç reddediliyor?
- Bu sonuç neyi kanıtlamaz?

Yalnızca sentetik yerel örnekler kullan.

[English](notes.md)
