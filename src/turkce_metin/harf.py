"""Türkçe kurallarına uygun büyük/küçük harf dönüşümleri.

Python'un yerleşik ``str.upper()`` ve ``str.lower()`` metotları Türkçedeki
noktalı/noktasız "i" ayrımını bilmez::

    "istanbul".upper()  ->  'ISTANBUL'   (yanlış, doğrusu 'İSTANBUL')

Bu modüldeki fonksiyonlar bu sorunu çözer.
"""

import re

__all__ = ["buyuk_harf", "kucuk_harf", "baslik", "ilk_harf_buyuk"]

_BUYUK_TABLO = str.maketrans({"i": "İ", "ı": "I"})
_KUCUK_TABLO = str.maketrans({"I": "ı", "İ": "i"})

# Boşluk olmayan karakter dizilerini (kelimeleri) yakalar.
_KELIME = re.compile(r"\S+")


def buyuk_harf(metin: str) -> str:
    """Metni Türkçe kurallarına göre BÜYÜK harfe çevirir.

    >>> buyuk_harf("istanbul ılık")
    'İSTANBUL ILIK'
    """
    return metin.translate(_BUYUK_TABLO).upper()


def kucuk_harf(metin: str) -> str:
    """Metni Türkçe kurallarına göre küçük harfe çevirir.

    >>> kucuk_harf("IŞIK İZMİR")
    'ışık izmir'
    """
    return metin.translate(_KUCUK_TABLO).lower()


def _kelimeyi_buyut(kelime: str) -> str:
    if not kelime:
        return kelime
    return buyuk_harf(kelime[0]) + kucuk_harf(kelime[1:])


def ilk_harf_buyuk(metin: str) -> str:
    """Metnin yalnızca ilk harfini büyük, gerisini küçük yapar.

    Baştaki boşluklar korunur; ilk *harf* büyütülür.

    >>> ilk_harf_buyuk("iSTANBUL BÜYÜK BİR ŞEHİR")
    'İstanbul büyük bir şehir'
    >>> ilk_harf_buyuk("  istanbul")
    '  İstanbul'
    """
    bosluk = len(metin) - len(metin.lstrip())
    return metin[:bosluk] + _kelimeyi_buyut(metin[bosluk:])


def baslik(metin: str) -> str:
    """Her kelimenin ilk harfini büyük, gerisini küçük yapar.

    Kesme işaretinden sonraki ekler küçük kalır (``str.title()`` bunu
    yanlış yapar).

    >>> baslik("istanbul'da ılık bir gün")
    "İstanbul'da Ilık Bir Gün"
    """
    return _KELIME.sub(lambda m: _kelimeyi_buyut(m.group(0)), metin)
