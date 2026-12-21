import subprocess
import sys

import pytest


def calistir(*args):
    return subprocess.run(
        [sys.executable, "-X", "utf8", "-m", "turkce_metin", *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=10,
    )


@pytest.mark.parametrize(
    "komut, girdi, beklenen",
    [
        ("slug", "Çok Güzel Bir Başlık", "cok-guzel-bir-baslik"),
        ("slug", "", ""),
        ("para", "1250,40", "bin iki yüz elli Türk lirası kırk kuruş"),
        ("para", "0.005", "bir kuruş"),
        ("buyuk", "istanbul ılık", "İSTANBUL ILIK"),
    ],
)
def test_komutlar(komut, girdi, beklenen):
    sonuc = calistir(komut, girdi)
    assert sonuc.returncode == 0
    assert sonuc.stdout == beklenen + "\n"
    assert sonuc.stderr == ""


def test_yardim():
    sonuc = calistir("--help")
    assert sonuc.returncode == 0
    assert "{slug,para,buyuk}" in sonuc.stdout


@pytest.mark.parametrize(
    "args",
    [(), ("para", "abc"), ("para", "-5"), ("para", "NaN"), ("para", "1e30"), ("slug",), ("bilinmeyen", "x")],
)
def test_gecersiz_kullanim(args):
    sonuc = calistir(*args)
    assert sonuc.returncode == 2
    assert sonuc.stdout == ""
    assert "error:" in sonuc.stderr
    assert "Traceback" not in sonuc.stderr
