"""
Test kontrolny - sprawdza, czy srodowisko i dane sa na miejscu.

Ten test ma przechodzic OD RAZU, przed napisaniem jakiegokolwiek kodu.
Jesli nie przechodzi, zglos to prowadzacemu - nie zaczynaj Czesci 2.

Uruchomienie (z katalogu glownego projektu):
    python -m pytest -v
"""

import csv
import os

SCIEZKA = os.path.join("data", "hr_signal.csv")


def test_plik_z_danymi_istnieje():
    assert os.path.exists(SCIEZKA), "Brak pliku data/hr_signal.csv"


def test_naglowki_kolumn():
    with open(SCIEZKA, encoding="utf-8") as f:
        naglowek = next(csv.reader(f))
    assert naglowek == ["czas (s)", "HR (bpm)"]


def test_biblioteki_dostepne():
    import matplotlib  # noqa: F401
    import pandas  # noqa: F401
