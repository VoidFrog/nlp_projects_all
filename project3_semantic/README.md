# Projekt 3: Analiza semantyczna - Sprawdzanie kolokacji

## Opis

Aplikacja do analizy semantycznej poprawnosci polaczen slownych (kolokacji) na podstawie danych z korpusow NLTK.

## Cel

Narzedzie pomaga okreslic czy kombinacje slow sa semantycznie poprawne, sprawdzajac jak czesto wystepuja razem w korpusie tekstowym. Przydatne dla:
- Osob uczacych sie jezyka - sprawdzanie czy frazy brzmi naturalnie
- Pisarzy - weryfikacja sensownosci polaczen slow
- Aplikacji NLP - walidacja generowanego tekstu

## Zrodla danych

Aplikacja korzysta z korpusow NLTK:
- **Brown Corpus** - ~57,000 zdan, ogolny jezyk angielski
- **Gutenberg Corpus** - ~79,000 zdan, literatura klasyczna
- **Inaugural Corpus** - ~4,600 zdan, przemowienia inauguracyjne
- **Webtext Corpus** - ~23,000 zdan, teksty internetowe

Lacznie: ~164,000 zdan do analizy.

## Funkcje

### Slownictwo
- **100 rzeczownikow** z tlumaczeniami polskimi
- **100 przymiotnikow** z tlumaczeniami polskimi
- **50 czasownikow przechodnich** z tlumaczeniami polskimi

### Typy analizy

#### 1. Kolokacje przymiotnik + rzeczownik
Sprawdzanie czy kombinacje przymiotnik-rzeczownik sa naturalne:
- "big dog" - bardzo czeste
- "blue sky" - bardzo czeste
- "purple elephant" - rzadkie
- "wooden water" - niepoprawne

#### 2. Kolokacje czasownik + dopelnienie
Sprawdzanie czy kombinacje czasownik-dopelnienie maja sens:
- "drink water" - bardzo czeste
- "read book" - bardzo czeste
- "drink fire" - niepoprawne
- "eat stone" - niepoprawne

### Poziomy poprawnosci

| Poziom | Kolor | Liczba wystapien | Znaczenie |
|--------|-------|------------------|-----------|
| Niepoprawne | Czerwony | 0 | Brak dowodow w korpusie |
| Bardzo rzadkie | Pomaranczowy | 1 | Bardzo niepospolite |
| Mozliwe | Jasny zielony | 2-5 | Prawdopodobnie poprawne |
| Czeste | Zielony | 6-10 | Na pewno poprawne |
| Bardzo czeste | Niebieski | 11+ | Standardowe uzycie |

## Pliki zrodlowe

- `main.py` - punkt wejscia aplikacji GUI
- `gui_app.py` - implementacja GUI w Tkinter
- `semantic_analyzer.py` - logika analizy i slownictwo
- `semantic_analysis_notebook.ipynb` - notebook Jupyter

## Wygenerowane pliki

Po uruchomieniu notebooka generowane sa nastepujace pliki:

- `collocation_network.png` - graf sieci kolokacji przymiotnik-rzeczownik (niebieski = przymiotniki, zielony = rzeczowniki)
- `validity_distribution.png` - rozklad poprawnosci kolokacji (wykres slupkowy)

## Uruchomienie

```bash
python main.py
```

## Wymagania

- Python 3.8+
- tkinter
- nltk (z korpusami: brown, gutenberg, webtext, inaugural, wordnet, punkt, averaged_perceptron_tagger)

## Instalacja NLTK

```python
import nltk
nltk.download('brown')
nltk.download('gutenberg')
nltk.download('webtext')
nltk.download('inaugural')
nltk.download('wordnet')
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger')
nltk.download('averaged_perceptron_tagger_eng')
nltk.download('universal_tagset')
```

## Instrukcja uzycia

1. Wybierz zakladke: "Przymiotnik + Rzeczownik" lub "Czasownik + Dopelnienie"
2. Wybierz slowa z rozwijanych list (tlumaczenia polskie widoczne ponizej)
3. Kliknij "Analizuj kolokacje"
4. Zobacz wynik:
   - Kolorowy wskaznik poprawnosci
   - Liczba wystapien w korpusie
   - Powiazane poprawne kombinacje

## Statystyki korpusu

Po zaladowaniu wszystkich korpusow:
- Przymiotnik+Rzeczownik: ~110,000 wystapien, ~72,000 unikalnych par
- Czasownik+Dopelnienie: ~94,000 wystapien, ~67,000 unikalnych par

Rozklad par wedlug liczby wystapien:
- 1x: ~83% (bardzo rzadkie)
- 2x: ~9.5%
- 3-5x: ~5.2%
- 6-10x: ~1.3%
- 11+x: ~0.8% (bardzo czeste)
