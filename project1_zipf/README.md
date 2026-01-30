# Projekt 1: Analiza statystyczna jezyka - Prawo Zipfa

## Opis

Projekt realizuje kompleksowa analize statystyczna korpusu jezyka naturalnego (szwedzkiego), skupiajac sie na:

1. **Weryfikacja Prawa Zipfa** - sprawdzenie czy czestotliwosc slow podlega rozkladowi potegowemu
2. **Analiza pokrycia slownictwa** - ile slow potrzeba do zrozumienia danego procentu tekstu
3. **Identyfikacja jadra jezyka** - znalezienie najczesciej polaczonych slow funkcyjnych
4. **Klasyfikacja slow** - podzial slow wedlug rangi czestotliwosci

## Prawo Zipfa

**Prawo Zipfa** mowi, ze w kazdym korpusie jezyka naturalnego:
- Czestotliwosc kazdego slowa jest odwrotnie proporcjonalna do jego rangi
- Iloczyn rangi x czestotliwosc jest w przyblizeniu staly

Przyklad:
- Najczestsze slowo wystepuje okolo 2x czesciej niz drugie
- Drugie najczestsze wystepuje okolo 2x czesciej niz czwarte

## Pliki

- `zipf_analysis.py` - modul Python z klasa ZipfAnalyzer
- `zipf_analysis_notebook.ipynb` - interaktywny notebook Jupyter

## Wygenerowane pliki

Po uruchomieniu analizy generowane sa nastepujace pliki:

- `zipf_verification.png` - wykres log-log czestotliwosci vs ranga + stala Zipfa
- `vocabulary_coverage.png` - krzywa pokrycia slownictwa z progami 50%, 90%, 95%
- `language_core_network.png` - graf sieci slow (wielkosc = globalne polaczenia, kolor = czestotliwosc)
- `vocabulary_coverage.csv` - pelna lista slow z ich pokryciem tekstu

## Wymagania

```
pandas
numpy
matplotlib
networkx
```

## Uzycie

```bash
python zipf_analysis.py
```

Lub przez notebook:
```bash
jupyter notebook zipf_analysis_notebook.ipynb
```

## Wyniki

Dla analizowanego korpusu szwedzkiego:
- Nachylenie log-log: okolo -1.35 (idealne: -1.00)
- R-squared: okolo 0.97 (bardzo dobre dopasowanie)
- Okolo 210 slow pokrywa 50% tekstu
- Prawo Zipfa jest potwierdzone

## Format danych wejsciowych

Plik `word_counts.pkl` zawiera slownik z:
- `df`: DataFrame z kolumnami ['word', 'count', 'rank', ...]
- `core_edges`: Lista krotek (slowo1, slowo2, waga)
- `core_words`: Lista zidentyfikowanych slow kluczowych
