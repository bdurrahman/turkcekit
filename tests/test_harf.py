import pytest

from turkce_metin import baslik, buyuk_harf, ilk_harf_buyuk, kucuk_harf


@pytest.mark.parametrize(
    "girdi, beklenen",
    [
        ("istanbul", "İSTANBUL"),
        ("ılık", "ILIK"),
        ("çiğdem öğüt", "ÇİĞDEM ÖĞÜT"),
        ("", ""),
        ("abc 123!", "ABC 123!"),
    ],
)
def test_buyuk_harf(girdi, beklenen):
    assert buyuk_harf(girdi) == beklenen


@pytest.mark.parametrize(
    "girdi, beklenen",
    [
        ("IŞIK", "ışık"),
        ("İZMİR", "izmir"),
        ("ÇİĞDEM ÖĞÜT", "çiğdem öğüt"),
        ("", ""),
    ],
)
def test_kucuk_harf(girdi, beklenen):
    assert kucuk_harf(girdi) == beklenen


def test_kucuk_harf_birlesik_nokta_uretmez():
    # Python'un kendi "İ".lower() sonucu 2 karakterdir ("i" + nokta).
    assert len(kucuk_harf("İ")) == 1


@pytest.mark.parametrize(
    "girdi, beklenen",
    [
        ("istanbul'da ılık bir gün", "İstanbul'da Ilık Bir Gün"),
        ("İZMİR  ve  IĞDIR", "İzmir  Ve  Iğdır"),
        ("", ""),
    ],
)
def test_baslik(girdi, beklenen):
    assert baslik(girdi) == beklenen


def test_ilk_harf_buyuk():
    assert ilk_harf_buyuk("iSTANBUL BÜYÜK BİR ŞEHİR") == "İstanbul büyük bir şehir"
    assert ilk_harf_buyuk("") == ""


def test_ilk_harf_buyuk_bostaki_bosluklari_korur():
    # Leading whitespace must be preserved while the first letter is capitalized.
    assert ilk_harf_buyuk(" istanbul") == " İstanbul"
    assert ilk_harf_buyuk("   iSTANBUL") == "   İstanbul"
    assert ilk_harf_buyuk("\tılık") == "\tIlık"
