"""
Wczytywanie danych i wizualizacja - OSOBA A.

Zadanie: zaimplementowac ponizsze funkcje przy pomocy agenta AI.
Nie zmieniaj nazw funkcji ani kolejnosci argumentow - main.py
zaklada dokladnie taki interfejs.
"""

import pandas as pd
import matplotlib
import os

matplotlib.use("Agg")  # zapis do pliku bez okna graficznego
import matplotlib.pyplot as plt  # noqa: E402


def wczytaj_dane(sciezka):
    """Wczytuje dane z pliku CSV i zwraca ramke danych (pandas.DataFrame).

    Plik ma dwie kolumny: 'czas (s)' oraz 'HR (bpm)'.

    Args:
        sciezka (str): sciezka do pliku CSV.

    Returns:
        pandas.DataFrame: wczytane dane.
    """
    df = pd.read_csv(sciezka)

    df["HR (bpm)"] = pd.to_numeric(df["HR (bpm)"], errors="coerce")
    df = df.dropna(subset=["HR (bpm)"])
    df = df[(df["HR (bpm)"] >= 30) & (df["HR (bpm)"] <= 220)]
    df = df.drop_duplicates(subset=["czas (s)"], keep="first")

    return df


def rysuj_wykres(df, plik_wyjsciowy):
    """Rysuje przebieg HR w czasie i zapisuje wykres do pliku PNG.

    Wykres powinien miec opisane osie oraz tytul.

    Args:
        df (pandas.DataFrame): dane zwrocone przez wczytaj_dane().
        plik_wyjsciowy (str): nazwa pliku PNG do zapisania.

    Returns:
        str: sciezka zapisanego pliku (ta sama, co plik_wyjsciowy).
    """
    katalog = os.path.dirname(os.path.abspath(plik_wyjsciowy))
    os.makedirs(katalog, exist_ok=True)

    fig, ax = plt.subplots()
    ax.plot(df["czas (s)"], df["HR (bpm)"])
    ax.set_xlabel("Czas (s)")
    ax.set_ylabel("HR (bpm)")
    ax.set_title("Przebieg tetna HR w czasie")
    fig.tight_layout()
    fig.savefig(plik_wyjsciowy)
    plt.close(fig)
    return plik_wyjsciowy
