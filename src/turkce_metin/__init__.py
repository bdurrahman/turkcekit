"""turkce-metin: Türkçe metinler için küçük ve bağımlılıksız araçlar."""

from .harf import baslik, buyuk_harf, ilk_harf_buyuk, kucuk_harf
from .sayi import parayi_yaziya, sayiyi_yaziya, sira_sayisi
from .sirala import sirala, sirala_anahtari
from .slug import ascii_yap, slug

__version__ = "0.1.0"

# İngilizce takma adlar (uluslararası kullanıcılar için).
upper = buyuk_harf
lower = kucuk_harf
title = baslik
capitalize = ilk_harf_buyuk
number_to_words = sayiyi_yaziya
ordinal_to_words = sira_sayisi
money_to_words = parayi_yaziya
slugify = slug
asciify = ascii_yap
sort = sirala
sort_key = sirala_anahtari

__all__ = [
    "buyuk_harf",
    "kucuk_harf",
    "baslik",
    "ilk_harf_buyuk",
    "sayiyi_yaziya",
    "sira_sayisi",
    "parayi_yaziya",
    "slug",
    "ascii_yap",
    "sirala",
    "sirala_anahtari",
    "upper",
    "lower",
    "title",
    "capitalize",
    "number_to_words",
    "ordinal_to_words",
    "money_to_words",
    "slugify",
    "asciify",
    "sort",
    "sort_key",
    "__version__",
]
