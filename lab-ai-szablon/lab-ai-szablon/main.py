"""
Analiza sygnalu HR - program glowny.

TEN PLIK JEST GOTOWY - nie trzeba go zmieniac.

Wasze zadanie to uzupelnienie funkcji w plikach:
    src/io_plot.py    - osoba A
    src/analysis.py   - osoba B

Program mozna uruchomic od razu (python main.py). Dopoki funkcje nie sa
gotowe, wypisze ostrzezenia i dane przykladowe - to normalne.

Opcjonalny argument to nazwa pliku wykresu, np. przed zmiana sposobu
czyszczenia danych:
    python main.py wykres_hr_przed.png
"""

import sys

from src.io_plot import wczytaj_dane, rysuj_wykres
from src.analysis import srednie_hr, maks_hr

SCIEZKA_DANYCH = "data/hr_signal.csv"
PLIK_WYKRESU = "wykres_hr.png"


def main():
    plik_wykresu = sys.argv[1] if len(sys.argv) > 1 else PLIK_WYKRESU
    print(f"Analiza pliku: {SCIEZKA_DANYCH}")

    df = wczytaj_dane(SCIEZKA_DANYCH)

    print(f"Liczba wierszy: {len(df)}")
    print(f"Wartosci HR:    {df['HR (bpm)'].count()}  (bez brakow danych)")
    print(f"Srednie HR:     {srednie_hr(df):.1f} bpm")
    print(f"Maksymalne HR:  {maks_hr(df):.1f} bpm")

    rysuj_wykres(df, plik_wykresu)
    print(f"Wykres zapisano do pliku: {plik_wykresu}")


if __name__ == "__main__":
    main()
