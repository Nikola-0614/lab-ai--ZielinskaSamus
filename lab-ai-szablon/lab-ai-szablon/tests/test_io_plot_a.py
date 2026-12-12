import math

import pandas as pd

from src.analysis import maks_hr, srednie_hr
from src.io_plot import rysuj_wykres, wczytaj_dane


def test_wczytaj_dane_odczytuje_csv(tmp_path):
    sciezka = tmp_path / "dane.csv"
    sciezka.write_text(
        "czas (s),HR (bpm)\n"
        "0,70\n"
        "1,75\n",
        encoding="utf-8",
    )

    df = wczytaj_dane(str(sciezka))

    assert isinstance(df, pd.DataFrame)
    assert df.columns.tolist() == ["czas (s)", "HR (bpm)"]
    assert df["czas (s)"].tolist() == [0, 1]
    assert df["HR (bpm)"].tolist() == [70, 75]


def test_wczytaj_dane_czyści_i_zachowuje_pierwszy_duplikat(tmp_path):
    sciezka = tmp_path / "dane.csv"
    sciezka.write_text(
        "czas (s),HR (bpm)\n"
        "0,30\n"
        "1,220\n"
        "2,\n"
        "3,29\n"
        "4,221\n"
        "5,80\n"
        "5,90\n",
        encoding="utf-8",
    )

    df = wczytaj_dane(str(sciezka))

    assert df["czas (s)"].tolist() == [0, 1, 5]
    assert df["HR (bpm)"].tolist() == [30, 220, 80]


def test_rysuj_wykres_zapisuje_png(tmp_path):
    df = pd.DataFrame({"czas (s)": [0, 1, 2], "HR (bpm)": [70, 75, 72]})
    sciezka = tmp_path / "wykres_hr.png"

    wynik = rysuj_wykres(df, str(sciezka))

    assert wynik == str(sciezka)
    assert sciezka.exists()
    assert sciezka.stat().st_size > 0
