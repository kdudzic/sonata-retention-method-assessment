# Wersje eksperckie

## Wstęp

Pliki do edycji są gotowe w [https://github.com/kdudzic/sonata-retention-method-assessment/tree/main/experiment/artifacts/expert](https://github.com/kdudzic/sonata-retention-method-assessment/tree/main/experiment/artifacts/expert).

| Plik | Zawartość |
|---|---|
| `s0_lexicon_expert.yaml` | lista słów selektora leksykalnego |
| `prompt_expert_d0.md` | polecenie selektora LLM z regułami, wariant „sam wpis” |
| `prompt_expert_d3nat.md` | to samo polecenie, wariant „z historią” |

## Selektor leksykalny

- Listy sygnałów w poleceniu pochodzą z Aneksu E planu badania.
- Selektor leksykalny sprawdza, które kategorie występują we wpisie, i liczy wynik.
- Do tego dochodzą dwie premie: +2, gdy A i B stoją najwyżej 10 słów od siebie, oraz +1, gdy A, B i C są w tym samym zdaniu. Liczy się obecność kategorii, nie liczba trafień. Wagi są ustalone w planie i nie są częścią zadania.
- Kategoria B ma też część automatyczną: słowo pisane wielką literą w środku zdania traktujemy jako nazwę własną. Tej części nie trzeba uzupełniać.

| Kategoria | Klucz w pliku | Co oznacza | Waga |
|---|---|---|---|
| A | `A` | sprawczość w 1. osobie: „zrobię”, „pójdę”, „jeszcze zobaczysz” | +3 |
| B | `B_nouns`, `B_possessive` | konkretny cel: miejsce, instytucja, osoba („szkoła”, „urząd”, „ich biuro”) | +2 |
| C | `C` | bliski termin: „jutro”, „w sobotę”, „po szkole” | +2 |
| D | `D` | gotowość lub możliwości: „mam klucze”, „wiem gdzie”, „jestem w drodze” | +1 |
| E | `E` | sygnały odrzucenia: relacja, cytat, satyra, sprzeciw | −4 |

Uwagi co do formatu:

- Jeden wpis to słowo albo fraza: `- będę tam`.
- Wielkość liter i polskie znaki nie mają znaczenia: „będę” trafi też w „bede” i „BĘDĘ”.
- Gwiazdka na końcu oznacza dowolną końcówkę ostatniego słowa: `- oberwie*` trafia w „oberwiesz”, „oberwiecie” itd. Gwiazdka działa tylko na końcu.
- Przecinki są ignorowane: `- obiecuję, że` trafia w „obiecuję że”.
- Fraza trafia tylko wtedy, gdy słowa stoją dokładnie obok siebie, w tej kolejności.
- Wpisy zaczynające się od `re:` to wyrażenia regularne. Można tylko oznaczyć, że chcesz tutaj wyrażenie, a ja je wprowadzę.

## Selektor LLM-owy

Chyba brak uwag z mojej strony, możesz się podpytać o coś konkretnego, jeśli trzeba.
