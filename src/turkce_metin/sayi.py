"""Sayıları ve para tutarlarını Türkçe yazıya çevirme."""

from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from typing import Union

__all__ = ["sayiyi_yaziya", "sira_sayisi", "parayi_yaziya"]

Sayi = Union[int, float, str, Decimal]

_BIRLER = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
_ONLAR = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]
_BUYUKLUKLER = ["", "bin", "milyon", "milyar", "trilyon", "katrilyon", "kentilyon"]
_SIRA_EKLERI = {
    "a": "ıncı", "ı": "ıncı",
    "e": "inci", "i": "inci",
    "o": "uncu", "u": "uncu",
    "ö": "üncü", "ü": "üncü",
}

_EN_BUYUK = 1000 ** len(_BUYUKLUKLER) - 1


def _uc_basamak(n: int) -> list:
    """0-999 arasındaki bir sayıyı kelime listesine çevirir."""
    kelimeler = []
    yuzler, kalan = divmod(n, 100)
    onlar, birler = divmod(kalan, 10)
    if yuzler:
        # "bir yüz" denmez, sadece "yüz" denir.
        if yuzler > 1:
            kelimeler.append(_BIRLER[yuzler])
        kelimeler.append("yüz")
    if onlar:
        kelimeler.append(_ONLAR[onlar])
    if birler:
        kelimeler.append(_BIRLER[birler])
    return kelimeler


def _kelimeler(n: int) -> list:
    if n == 0:
        return ["sıfır"]
    if n > _EN_BUYUK:
        raise ValueError(f"Sayı çok büyük, en fazla {_EN_BUYUK} olabilir.")

    gruplar = []
    while n:
        n, grup = divmod(n, 1000)
        gruplar.append(grup)

    kelimeler = []
    for basamak in range(len(gruplar) - 1, -1, -1):
        grup = gruplar[basamak]
        if not grup:
            continue
        # "bir bin" denmez, sadece "bin" denir.
        if not (grup == 1 and basamak == 1):
            kelimeler.extend(_uc_basamak(grup))
        if basamak:
            kelimeler.append(_BUYUKLUKLER[basamak])
    return kelimeler


def _birlestir(kelimeler: list, bitisik: bool) -> str:
    return ("" if bitisik else " ").join(kelimeler)


def sayiyi_yaziya(sayi: int, bitisik: bool = False) -> str:
    """Bir tam sayıyı Türkçe yazıya çevirir.

    Args:
        sayi: Çevrilecek tam sayı. Negatif olabilir.
        bitisik: ``True`` ise kelimeler arasına boşluk konmaz
            (çek ve senetlerde böyle yazılır).

    >>> sayiyi_yaziya(1923)
    'bin dokuz yüz yirmi üç'
    >>> sayiyi_yaziya(-15)
    'eksi on beş'
    >>> sayiyi_yaziya(250, bitisik=True)
    'ikiyüzelli'
    """
    if isinstance(sayi, bool) or not isinstance(sayi, int):
        raise TypeError("sayiyi_yaziya yalnızca tam sayı (int) kabul eder.")
    if sayi < 0:
        return "eksi " + _birlestir(_kelimeler(-sayi), bitisik)
    return _birlestir(_kelimeler(sayi), bitisik)


def sira_sayisi(sayi: int) -> str:
    """Bir tam sayıyı Türkçe sıra sayısı olarak yazar.

    Birden çok kelimeden oluşan sayılarda yalnızca son kelime ek alır.

    >>> sira_sayisi(3)
    'üçüncü'
    >>> sira_sayisi(24)
    'yirmi dördüncü'
    """
    metin = sayiyi_yaziya(sayi)
    son_unlu = next(harf for harf in reversed(metin) if harf in _SIRA_EKLERI)
    ek = _SIRA_EKLERI[son_unlu]
    if metin[-1] in _SIRA_EKLERI:
        ek = ek[1:]  # iki + nci, altı + ncı
    elif metin.endswith("dört"):
        metin = metin[:-1] + "d"
    return metin + ek


def _decimal(tutar: Sayi) -> Decimal:
    if isinstance(tutar, bool):
        raise TypeError("Tutar bir sayı olmalı.")
    if isinstance(tutar, float):
        # float'ı önce metne çeviriyoruz ki 0.1 gibi değerler
        # 0.1000000000000000055 gibi görünmesin.
        tutar = repr(tutar)
    try:
        sonuc = Decimal(str(tutar).strip().replace(",", "."))
    except InvalidOperation:
        raise ValueError(f"Geçersiz tutar: {tutar!r}") from None
    if not sonuc.is_finite():
        raise ValueError(f"Geçersiz tutar: {tutar!r}")
    return sonuc


def parayi_yaziya(
    tutar: Sayi,
    para_birimi: str = "Türk lirası",
    alt_birim: str = "kuruş",
    yalniz: bool = False,
    bitisik: bool = False,
) -> str:
    """Bir para tutarını Türkçe yazıya çevirir (fatura, çek, makbuz için).

    Kuruş kısmı iki basamağa yuvarlanır.

    Args:
        tutar: Tutar. ``1250.40``, ``"1250,40"`` ya da ``Decimal`` olabilir.
        para_birimi: Ana birimin adı (ör. ``"TL"``, ``"Euro"``).
        alt_birim: Alt birimin adı (ör. ``"Kr"``, ``"sent"``).
        yalniz: ``True`` ise başa "Yalnız" eklenir (faturalardaki gibi).
        bitisik: ``True`` ise sayılar bitişik yazılır.

    >>> parayi_yaziya(1250.40)
    'bin iki yüz elli Türk lirası kırk kuruş'
    >>> parayi_yaziya("99,90", para_birimi="TL", alt_birim="Kr", yalniz=True)
    'Yalnız doksan dokuz TL doksan Kr'
    """
    deger = _decimal(tutar)
    if deger < 0:
        raise ValueError("Para tutarı negatif olamaz.")

    deger = deger.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    ana = int(deger)
    alt = int((deger - ana) * 100)

    parcalar = []
    if ana or not alt:
        parcalar.append(f"{_birlestir(_kelimeler(ana), bitisik)} {para_birimi}")
    if alt:
        parcalar.append(f"{_birlestir(_kelimeler(alt), bitisik)} {alt_birim}")

    metin = " ".join(parcalar)
    return f"Yalnız {metin}" if yalniz else metin
