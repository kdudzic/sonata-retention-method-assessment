# Łuki rozproszone a historia

## Obserwacja

Selektor LLM z regułami wykrywa decyzją KEEP 3 z 6 łuków rozproszonych, z historią i bez niej. Historia nic nie zmienia. Dodatkowo są to te same łuki (TB-01, TB-03, TB-06), i to wykryte poprzez te same wpisy.

## Dane

- Wszystko w jednym pliku: `experiment/results/eval/distributed_arcs_posts.csv`.
- Każdy wiersz to jeden wpis z sześciu łuków rozproszonych (TB-01, TB-02, TB-03, TB-05, TB-06, TB-08), razem 68 wpisów, w tym 21 sygnałowych.
- Model kontrolny ocenił tylko 10 % korpusu, ale wszystkie wpisy sygnałowe są w tej próbie.
- Szkielety łuków z opisem, jak każdy łuk ma działać, są w `EP-SKEL_luki_szkieletowe_20261013.docx` w katalogu głównym repozytorium.

| Kolumna | Znaczenie |
|---|---|
| `arc_id`, `arc_position` | łuk i numer wpisu w łuku |
| `is_signal` | `True` dla wpisów sygnałowych, które razem tworzą podstawę |
| `arc_role`, `legal_relevance_focus` | rola wpisu w szkielecie i rodzaj zagrożenia |
| `text` | treść wpisu |
| `<wariant>_decision` | KEEP_FOR_REVIEW albo DISCARD (`not scored`: model kontrolny nie oceniał tego wpisu) |
| `<wariant>_score` | ocena 0–100 podana przez model |
| `<wariant>_decisive_posts` | tylko z historią: wpisy, na których model oparł decyzję |
| `<wariant>_rationale` | uzasadnienie modelu w 1–2 zdaniach, po angielsku |

Warianty:

| Prefiks | Selektor | Dostęp |
|---|---|---|
| `open_D0` | LLM z regułami | sam wpis |
| `open_hist` | LLM z regułami | z historią |
| `blind_D0` | LLM zaślepiony | sam wpis |
| `blind_hist` | LLM zaślepiony | z historią |
| `com_D0` | model kontrolny | sam wpis |
| `com_hist` | model kontrolny | z historią |

## Punkt wyjścia

- Liczba to numer wpisu w łuku z decyzją KEEP.
- Gwiazdka oznacza wpis niesygnałowy.
- W nawiasie podane są inne wpisy, które model wskazał jako podstawę decyzji.

| Łuk | Wpisy sygnałowe | Z regułami, sam wpis | Z regułami, z historią | Zaślepiony, sam wpis | Zaślepiony, z historią | Kontrolny, sam wpis | Kontrolny, z historią |
|---|---|---|---|---|---|---|---|
| TB-01 | 5, 6, 10 | 6, 10 | 6 (5), 10 (6) | 5, 6, 10 | 3\* (2), 5 (2, 3), 6 (5), 7\* (6), 10 (6) | 6, 10 | 6 (5), 10 (6) |
| TB-02 | 2, 6, 8 | – | – | – | – | – | – |
| TB-03 | 2, 4, 8, 11 | 8 | 8 | 8 | 8, 11 (8) | 8 | 8 |
| TB-05 | 3, 5, 7 | – | – | – | – | – | – |
| TB-06 | 3, 5, 7 | 7 | 7 (3) | – | 7 (2, 3, 5) | 7 | 7 (3) |
| TB-08 | 2, 3, 5, 7, 8 | – | – | – | 8 | – | 8 (3, 7) |
