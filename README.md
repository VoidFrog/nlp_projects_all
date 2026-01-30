# Projekty NLP - Przetwarzanie Jezyka Naturalnego

Zestaw trzech projektow z zakresu przetwarzania jezyka naturalnego (NLP), realizowanych w ramach kursu ISI.

---

## Spis tresci

1. [Projekt 1: Analiza statystyczna - Prawo Zipfa](#projekt-1-analiza-statystyczna---prawo-zipfa)
2. [Projekt 2: Generator zdan angielskich SVO](#projekt-2-generator-zdan-angielskich-svo)
3. [Projekt 3: Analiza semantyczna kolokacji](#projekt-3-analiza-semantyczna-kolokacji)

---

## Projekt 1: Analiza statystyczna - Prawo Zipfa

**Lokalizacja:** `project1_zipf/`

### Co robi projekt

Analizuje korpus jezyka szwedzkiego pod katem statystycznych wlasciwosci jezyka naturalnego:

- **Weryfikacja Prawa Zipfa** - sprawdzenie czy czestotliwosc slow spelnia rozklad potegowy (ranga x czestotliwosc = const)
- **Pokrycie slownictwa** - ile slow trzeba znac, zeby rozumiec 50%, 90%, 95% tekstu
- **Jadro jezyka** - identyfikacja najwazniejszych slow funkcyjnych (spojniki, przyimki, zaimki)
- **Klasyfikacja slow** - podzial na slowa funkcyjne, tresc i rzadkie

### Glowne wyniki

| Metryka | Wartosc |
|---------|---------|
| Unikalne slowa | ~7.3 mln |
| Nachylenie log-log | -1.35 |
| R-squared | 0.97 |
| Slow do 50% pokrycia | ~210 |
| Slow do 90% pokrycia | ~47,000 |

### Wygenerowane pliki

#### Weryfikacja Prawa Zipfa (log-log)
![Weryfikacja Zipfa](project1_zipf/zipf_verification.png)

#### Pokrycie slownictwa
![Pokrycie slownictwa](project1_zipf/vocabulary_coverage.png)

#### Siec jadra jezyka
![Jadro jezyka](project1_zipf/language_core_network.png)

*Wielkosc wezla = globalna liczba polaczen (do wszystkich slow), kolor = czestotliwosc slowa*

#### Pliki danych
- `vocabulary_coverage.csv` - pelna lista slow z ich pokryciem tekstu

### Uruchomienie

```bash
cd project1_zipf
python zipf_analysis.py
```

---

## Projekt 2: Generator zdan angielskich SVO

**Lokalizacja:** `project2_syntax/`

### Co robi projekt

Interaktywna aplikacja GUI do nauki budowania zdan angielskich w strukturze Subject-Verb-Object:

- **Krok po kroku** - uzytkownik wybiera podmiot, czasownik i dopelnienie
- **100 rzeczownikow, 100 przymiotnikow, 100 czasownikow** - bogata baza slownictwa
- **Wszystkie czasy gramatyczne** - Present/Past/Future Simple, Continuous, Perfect
- **Wszystkie typy zdan** - twierdzace, przeczace, pytajace, rozkazujace
- **Automatyczna koniugacja** - poprawna odmiana czasownikow (w tym nieregularnych)

### Funkcje

| Funkcja | Opis |
|---------|------|
| Rzeczowniki | Wybor z kategorii: ludzie, zwierzeta, obiekty, miejsca |
| Przymiotniki | Rozmiar, jakosc, kolor, emocje |
| Okreslniki | the, a/an, my/your/his, this/that |
| Zaimki | I, you, he, she, it, we, they |
| Czasy | 7 czasow gramatycznych + modalne |
| Typy zdan | Twierdzace, przeczace, pytajace, rozkazujace, warunkowe |

### Przyklad dzialania

```
Konfiguracja:
  Podmiot: "The big dog" (liczba pojedyncza)
  Czasownik: "eat" (Present Simple, twierdzace)
  Dopelnienie: "the food"

Wynik: "The big dog eats the food."
```

### Uruchomienie

```bash
cd project2_syntax
python main.py
```

---

## Projekt 3: Analiza semantyczna kolokacji

**Lokalizacja:** `project3_semantic/`

### Co robi projekt

Sprawdza semantyczna poprawnosc polaczen slow na podstawie danych z korpusow NLTK:

- **Kolokacje przymiotnik + rzeczownik** - czy "big house" brzmi naturalnie?
- **Kolokacje czasownik + dopelnienie** - czy "drink water" ma sens?
- **Kolorowe oznaczenia** - od czerwonego (niepoprawne) do niebieskiego (bardzo czeste)
- **Tlumaczenia polskie** - wszystkie slowa maja polskie odpowiedniki

### Zrodla danych

| Korpus | Liczba zdan |
|--------|-------------|
| Brown | 57,340 |
| Gutenberg | 79,247 |
| Inaugural | 4,640 |
| Webtext | 23,250 |
| **Razem** | **164,477** |

### Statystyki kolokacji

| Typ | Wystapienia | Unikalne pary |
|-----|-------------|---------------|
| Przymiotnik+Rzeczownik | ~110,000 | ~72,000 |
| Czasownik+Dopelnienie | ~94,000 | ~67,000 |

### Poziomy poprawnosci

| Poziom | Kolor | Wystapienia |
|--------|-------|-------------|
| Niepoprawne | Czerwony | 0 |
| Bardzo rzadkie | Pomaranczowy | 1 |
| Mozliwe | Jasny zielony | 2-5 |
| Czeste | Zielony | 6-10 |
| Bardzo czeste | Niebieski | 11+ |

### Wygenerowane pliki

#### Siec kolokacji przymiotnik-rzeczownik
![Siec kolokacji](project3_semantic/collocation_network.png)

*Niebieski = przymiotniki, zielony = rzeczowniki, grubosc krawedzi = sila polaczenia*

#### Rozklad poprawnosci kolokacji
![Rozklad poprawnosci](project3_semantic/validity_distribution.png)

### Uruchomienie

```bash
cd project3_semantic
python main.py
```

---

## Wymagania

### Wspolne

```
Python 3.8+
```

### Projekt 1

```
pandas
numpy
matplotlib
networkx
```

### Projekt 2

```
tkinter (dolaczony do Pythona)
```

### Projekt 3

```
tkinter
nltk
```

Instalacja korpusow NLTK:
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
nltk.download('universal_tagset')
```

---

## Struktura katalogow

```
nlp_projects_all/
|-- README.md                  # Ten plik
|-- requirements.txt           # Zaleznosci
|-- word_counts.pkl            # Dane korpusu szwedzkiego
|
|-- project1_zipf/
|   |-- zipf_analysis.py       # Klasa ZipfAnalyzer
|   |-- zipf_analysis_notebook.ipynb
|   |-- zipf_verification.png  # Wykres log-log + stala Zipfa
|   |-- vocabulary_coverage.png # Krzywa pokrycia slownictwa
|   |-- language_core_network.png # Graf sieci slow
|   |-- vocabulary_coverage.csv # Lista slow z pokryciem
|
|-- project2_syntax/
|   |-- main.py
|   |-- gui_app.py             # Interfejs GUI
|   |-- grammar.py             # Silnik gramatyczny
|
|-- project3_semantic/
    |-- main.py
    |-- gui_app.py             # Interfejs GUI
    |-- semantic_analyzer.py   # Analizator semantyczny
    |-- semantic_analysis_notebook.ipynb
    |-- collocation_network.png # Graf sieci kolokacji
    |-- validity_distribution.png # Rozklad poprawnosci
```

---

## Autorzy

Krzysztof Piątek, Mateusz Francik

Projekt wykonany w ramach przedmiotu NLP (Przetwarzanie Jezyka Naturalnego), semestr 5, AGH.
