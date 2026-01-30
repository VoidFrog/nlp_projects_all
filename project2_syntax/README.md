# Projekt 2: Generator zdan angielskich SVO

## Opis

Interaktywna aplikacja GUI do nauki gramatyki angielskiej poprzez budowanie zdan w strukturze Podmiot-Orzeczenie-Dopelnienie (Subject-Verb-Object).

## Funkcje

### Silnik gramatyczny
- **100 rzeczownikow** podzielonych na kategorie (ludzie, zwierzeta, obiekty, miejsca)
- **100 przymiotnikow** (rozmiar, jakosc, kolor, emocje)
- **100 czasownikow** z automatyczna obsluga form nieregularnych
- Poprawna pluralizacja rzeczownikow (w tym formy nieregularne)
- Pelna koniugacja czasownikow dla wszystkich glownych czasow
- Obsluga zaimkow (podmiot vs dopelnienie)

### Typy zdan
- Twierdzace: "The dog eats the food."
- Przeczace: "The dog does not eat the food."
- Pytajace: "Does the dog eat the food?"
- Rozkazujace: "Eat the food!"
- Warunkowe: "The dog would eat the food."

### Czasy
- Present Simple
- Past Simple
- Future Simple
- Present Continuous
- Past Continuous
- Present Perfect
- Czasowniki modalne (can, must, should)

### Opcje frazy rzeczownikowej
- Rzeczowniki z/bez przymiotnikow
- Zaimki (I, you, he, she, it, we, they)
- Okreslniki: the, a/an, my/your/his/her, this/that

## Pliki

- `main.py` - punkt wejscia aplikacji
- `gui_app.py` - implementacja GUI w Tkinter
- `grammar_engine.py` - logika gramatyczna i slownictwo

## Uruchomienie

```bash
python main.py
```

## Wymagania

- Python 3.8+
- tkinter (zwykle dolaczony do Pythona)

## Instrukcja uzycia

### Krok 1: Konfiguracja podmiotu
1. Wybierz typ slowa (rzeczownik lub zaimek)
2. Dla rzeczownikow: wybierz slowo, okreslnik, opcjonalnie przymiotnik, liczbe
3. Dla zaimkow: wybierz osobe, liczbe, rodzaj

### Krok 2: Konfiguracja czasownika
1. Wybierz czasownik z listy
2. Wybierz typ zdania (twierdzace, przeczace, pytanie)
3. Wybierz czas gramatyczny

### Krok 3: Konfiguracja dopelnienia
Analogicznie do podmiotu.

### Krok 4: Wynik
Program generuje gramatycznie poprawne zdanie z:
- Wlasciwa koniugacja czasownika
- Poprawny szyk wyrazow
- Zgodnosc podmiotu z orzeczeniem
- Odpowiednia interpunkcja

## Przyklady

| Konfiguracja | Wynik |
|--------------|-------|
| Podmiot: "The big dog" (lp), Czasownik: "eat" (present, +), Dopelnienie: "the food" | "The big dog eats the food." |
| Podmiot: "They", Czasownik: "play" (past, -), Dopelnienie: "the game" | "They did not play the game." |
| Podmiot: "She", Czasownik: "read" (present perfect, ?), Dopelnienie: "this book" | "Has she read this book?" |
