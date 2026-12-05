# Gün 72 — Eşleştirilmiş Recall ve Tarama Hatası Kapsaması

## Paydanın önemi

YARA tarama hatası temiz bir eşleşmeme sonucu değildir. Eski ve yeni kural sürümünü karşılaştırırken iki çalıştırmada da kullanılabilir sonuç alınan aynı pozitif örnekleri kullan. Dışlanan örnek kimliklerini sakla ve eşleştirilmiş grubun kapsamasını raporla. Bu, tüm korpusun recall değeri değil koşullu recall değeridir; dışlamalar tahmini yanlı hâle getirebilir.

| Pozitif örnek | Eski | Yeni | Durum |
|---|---|---|---|
| a | match | no_match | kayıp |
| b | error | match | dışlandı |
| c | no_match | match | kazanım |

İki recall değeri 1/2, fark 0, kazanım ve kayıp birer adet, kapsama 2/3'tür. Sıfır fark aynı örneklerin tespit edildiğini göstermez. Bütün çiftler dışlanırsa recall ve fark sıfır değil tanımsızdır.

## Çalıştırma

```sh
python lab.py
python -m unittest -v test_lab.py
```

[Uygulama](lab.py) kesin kesirler kullanır; [testler](test_lab.py) hata, boş payda, tekrar eden örnek kimliği ve kazanım/kayıp senaryolarını inceler.

## Alıştırmalar

1. b örneğindeki error durumunu no_match yap. Cevap: kapsama 1, eski recall 1/3, yeni recall 2/3, fark +1/3.
2. Yeni sonuçların tamamını error yap; kapsamanın neden sıfır ve farkın neden tanımsız olduğunu açıkla.
3. Tek dosya ailesinde yoğunlaşan tarama zaman aşımının yanlılık oluşturmasını tartış.
4. Negatif etiketler için ayrı bir eşleştirilmiş yanlış pozitif oranı ekle.

Bu lab sentetik tarama sonuçlarını modeller; YARA motorunu çalıştırmaz ve gerçek zararlı yazılım performansını ölçmez. Gerçek değerlendirmede kural sürümü, örnek hash'i, tarama sınırı ve motor sürümü de kaydedilmelidir.
