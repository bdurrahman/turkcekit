"""Türkçe metin araçlarını komut satırından kullanmayı sağlar."""

import argparse
from decimal import InvalidOperation

from .harf import buyuk_harf
from .sayi import parayi_yaziya
from .slug import slug


def main() -> None:
    """Komut satırı argümanlarını okur ve sonucu ekrana yazar."""
    parser = argparse.ArgumentParser(
        prog="python -m turkce_metin", description="Türkçe metin araçları"
    )
    komutlar = parser.add_subparsers(dest="komut", required=True)

    slug_parser = komutlar.add_parser("slug", help="İnternet adresine uygun metin üretir")
    slug_parser.add_argument("metin")
    slug_parser.set_defaults(islem=lambda args: slug(args.metin))

    para_parser = komutlar.add_parser("para", help="Para tutarını yazıyla gösterir")
    para_parser.add_argument("tutar")
    para_parser.set_defaults(islem=lambda args: parayi_yaziya(args.tutar))

    buyuk_parser = komutlar.add_parser("buyuk", help="Metni Türkçe büyük harfe çevirir")
    buyuk_parser.add_argument("metin")
    buyuk_parser.set_defaults(islem=lambda args: buyuk_harf(args.metin))

    args = parser.parse_args()
    try:
        sonuc = args.islem(args)
    except ValueError as hata:
        parser.error(str(hata))
    except InvalidOperation:
        parser.error(f"Geçersiz tutar: {args.tutar!r}")
    print(sonuc)


if __name__ == "__main__":
    main()
