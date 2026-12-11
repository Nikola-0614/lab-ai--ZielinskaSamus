# Laboratorium 4 — szablon projektu

Projekt do ćwiczenia „Programowanie zespołowe w Pythonie ze wsparciem agentów SI”.

Szczegółowy przebieg ćwiczenia, podział pracy, wymagania i sposób oddania opisuje instrukcja udostępniona przez prowadzącego na platformie eNauczanie.

## Pliki projektu

- `main.py` — gotowy program główny; nie zmieniaj go.
- `src/io_plot.py` — funkcje odczytu danych i rysowania wykresu, uzupełniane przez osobę A.
- `src/analysis.py` — funkcje statystyczne, uzupełniane przez osobę B.
- `data/hr_signal.csv` — dane dydaktyczne; nie zmieniaj pliku źródłowego.
- `tests/test_smoke.py` — dostarczone testy kontrolne; nie zmieniaj ich.
- `wyniki` — pusty katalog na wykresy.
- `AI_LOG_TEMPLATE.tex` — wzorzec raportu do skopiowania do Overleafa i uzupełnienia indywidualnie.
- `requirements.txt` — lista wymaganych bibliotek.

Zachowaj nazwy funkcji i kolejność ich argumentów. Nie usuwaj plików `src/__init__.py` ani `conftest.py`.

## Uruchomienie

Polecenia wykonuj w katalogu projektu, w środowisku wskazanym przez prowadzącego.

Uruchomienie testów:

```text
python -m pytest -v
```

Uruchomienie programu:

```text
python main.py
```

Możesz podać nazwę pliku wykresu:

```text
python main.py nazwa_wykresu.png
```

## Zachowanie początkowe

Funkcje w szablonie wymagają uzupełnienia. Początkowo zwracają wartości zastępcze i wypisują ostrzeżenia `[!]`. Wykres nie powstaje, dopóki nie zaimplementujesz funkcji rysującej.

Dostarczone testy sprawdzają obecność danych, nagłówki CSV i dostępność bibliotek. Ich pozytywny wynik nie oznacza, że funkcje programu zostały poprawnie zaimplementowane.