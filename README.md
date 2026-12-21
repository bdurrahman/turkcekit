# turkce-metin

[![Testler](https://github.com/bdurrahman/turkcekit/actions/workflows/test.yml/badge.svg)](https://github.com/bdurrahman/turkcekit/actions/workflows/test.yml)

Türkçe metinler için küçük, hızlı ve **hiçbir ek paket gerektirmeyen** Python araçları.

Python'un kendi metin fonksiyonları Türkçeyi bilmez:

```python
>>> "istanbul".upper()
'ISTANBUL'                      # doğrusu: İSTANBUL
>>> sorted(["şeker", "çay", "elma"])
['elma', 'çay', 'şeker']        # doğrusu: çay, elma, şeker
```

`turkce-metin` bu sorunları çözer.

## Kurulum

```bash
pip install turkce-metin
```

Python 3.10 ve üzeri gerekir.

## Kullanım

### Doğru büyük/küçük harf

```python
from turkce_metin import buyuk_harf, kucuk_harf, baslik, ilk_harf_buyuk

buyuk_harf("istanbul ılık")          # 'İSTANBUL ILIK'
kucuk_harf("IŞIK İZMİR")             # 'ışık izmir'
baslik("istanbul'da ılık bir gün")   # "İstanbul'da Ilık Bir Gün"
ilk_harf_buyuk("iSTANBUL GÜZEL")     # 'İstanbul güzel'
```

### Sayıyı yazıya çevirme

```python
from turkce_metin import sayiyi_yaziya

sayiyi_yaziya(1923)                 # 'bin dokuz yüz yirmi üç'
sayiyi_yaziya(-15)                  # 'eksi on beş'
sayiyi_yaziya(250, bitisik=True)    # 'ikiyüzelli'
```

### Parayı yazıya çevirme (fatura, çek, makbuz)

```python
from turkce_metin import parayi_yaziya

parayi_yaziya(1250.40)
# 'bin iki yüz elli Türk lirası kırk kuruş'

parayi_yaziya("99,90", para_birimi="TL", alt_birim="Kr", yalniz=True)
# 'Yalnız doksan dokuz TL doksan Kr'

parayi_yaziya(15.5, para_birimi="Euro", alt_birim="sent")
# 'on beş Euro elli sent'
```

Tutar `float`, `int`, `Decimal` ya da `"1250,40"` gibi bir metin olabilir. Kuruş iki basamağa yuvarlanır.

### Slug (internet adresi) üretme

```python
from turkce_metin import slug, ascii_yap

slug("Çok Güzel Bir İstanbul Gezisi!")   # 'cok-guzel-bir-istanbul-gezisi'
slug("Türkçe metin", ayirici="_")        # 'turkce_metin'
ascii_yap("Çağrı Öğüt")                  # 'Cagri Ogut'
```

### Türk alfabesine göre sıralama

```python
from turkce_metin import sirala, sirala_anahtari

sirala(["şeker", "çay", "sabun", "elma", "ılık", "ikra"])
# ['çay', 'elma', 'ılık', 'ikra', 'sabun', 'şeker']

# Kendi listelerinizde anahtar olarak da kullanabilirsiniz:
sorted(kisiler, key=lambda k: sirala_anahtari(k.ad))
```

### İngilizce adlar

Her fonksiyonun İngilizce bir takma adı da var: `upper`, `lower`, `title`, `capitalize`, `number_to_words`, `money_to_words`, `slugify`, `asciify`, `sort`, `sort_key`.

## Komut satırından kullanım

Python kodu yazmadan metinleri doğrudan terminalde dönüştürebilirsiniz:

```bash
python -m turkce_metin slug "Çok Güzel Bir Başlık"
# cok-guzel-bir-baslik

python -m turkce_metin para 1250,40
# bin iki yüz elli Türk lirası kırk kuruş

python -m turkce_metin buyuk "istanbul"
# İSTANBUL
```

Kullanılabilir komutları görmek için `python -m turkce_metin --help` yazın.

## Katkıda bulunmak

Hata bulduysanız ya da bir fikriniz varsa [bir issue açın](https://github.com/bdurrahman/turkcekit/issues). Kod katkısı için [CONTRIBUTING.md](CONTRIBUTING.md) dosyasına bakın. Yeni başlayanlar da çekinmeden katkı yapabilir.

## Lisans

[MIT](LICENSE)
