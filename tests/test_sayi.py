from decimal import Decimal

import pytest

from turkce_metin import ordinal_to_words, parayi_yaziya, sayiyi_yaziya, sira_sayisi


@pytest.mark.parametrize(
    "sayi, beklenen",
    [
        (0, "sıfır"),
        (1, "bir"),
        (10, "on"),
        (11, "on bir"),
        (100, "yüz"),
        (101, "yüz bir"),
        (200, "iki yüz"),
        (999, "dokuz yüz doksan dokuz"),
        (1000, "bin"),
        (1001, "bin bir"),
        (1923, "bin dokuz yüz yirmi üç"),
        (2000, "iki bin"),
        (10000, "on bin"),
        (101000, "yüz bir bin"),
        (1000000, "bir milyon"),
        (1001000, "bir milyon bin"),
        (2500000000, "iki milyar beş yüz milyon"),
        (-15, "eksi on beş"),
    ],
)
def test_sayiyi_yaziya(sayi, beklenen):
    assert sayiyi_yaziya(sayi) == beklenen


def test_sayiyi_yaziya_bitisik():
    assert sayiyi_yaziya(250, bitisik=True) == "ikiyüzelli"


@pytest.mark.parametrize("yanlis", [1.5, "12", True, None])
def test_sayiyi_yaziya_tam_sayi_ister(yanlis):
    with pytest.raises(TypeError):
        sayiyi_yaziya(yanlis)


def test_sayiyi_yaziya_cok_buyuk():
    with pytest.raises(ValueError):
        sayiyi_yaziya(10**21)


@pytest.mark.parametrize(
    "sayi, beklenen",
    [
        (0, "sıfırıncı"),
        (1, "birinci"),
        (2, "ikinci"),
        (3, "üçüncü"),
        (4, "dördüncü"),
        (5, "beşinci"),
        (6, "altıncı"),
        (9, "dokuzuncu"),
        (10, "onuncu"),
        (20, "yirminci"),
        (40, "kırkıncı"),
        (100, "yüzüncü"),
        (104, "yüz dördüncü"),
        (2000, "iki bininci"),
        (10**9, "bir milyarıncı"),
        (-24, "eksi yirmi dördüncü"),
    ],
)
def test_sira_sayisi(sayi, beklenen):
    assert sira_sayisi(sayi) == beklenen


def test_sira_sayisi_ingilizce_takma_adi():
    assert ordinal_to_words is sira_sayisi


@pytest.mark.parametrize("yanlis", [1.5, "12", True, None])
def test_sira_sayisi_tam_sayi_ister(yanlis):
    with pytest.raises(TypeError):
        sira_sayisi(yanlis)


def test_sira_sayisi_cok_buyuk():
    with pytest.raises(ValueError):
        sira_sayisi(10**21)


@pytest.mark.parametrize(
    "tutar, beklenen",
    [
        (1250.40, "bin iki yüz elli Türk lirası kırk kuruş"),
        ("1250,40", "bin iki yüz elli Türk lirası kırk kuruş"),
        (Decimal("1250.4"), "bin iki yüz elli Türk lirası kırk kuruş"),
        (100, "yüz Türk lirası"),
        (0, "sıfır Türk lirası"),
        (0.5, "elli kuruş"),
        (0.1, "on kuruş"),
        (1.005, "bir Türk lirası bir kuruş"),
        (9.999, "on Türk lirası"),
    ],
)
def test_parayi_yaziya(tutar, beklenen):
    assert parayi_yaziya(tutar) == beklenen


def test_parayi_yaziya_secenekler():
    assert (
        parayi_yaziya("99,90", para_birimi="TL", alt_birim="Kr", yalniz=True)
        == "Yalnız doksan dokuz TL doksan Kr"
    )
    assert parayi_yaziya(250.5, bitisik=True) == "ikiyüzelli Türk lirası elli kuruş"


@pytest.mark.parametrize("yanlis", [-1, "abc", "nan", float("inf")])
def test_parayi_yaziya_gecersiz(yanlis):
    with pytest.raises(ValueError):
        parayi_yaziya(yanlis)
