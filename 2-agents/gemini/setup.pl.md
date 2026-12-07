# KAIWA: instrukcja konfiguracji (Google Gemini)

<picture><source media="(prefers-color-scheme: dark)" srcset="../../design/logo/kaiwa-logo-hell.svg"><img src="../../design/logo/kaiwa-logo.svg" alt="KAIWA" width="240"></picture>

**Languages / języki:** [English](setup.en.md) · [Polski](setup.pl.md)

Produkt 26.01, wersja 0.2.3 (robocza), 22.11.2026. Nie wydana. Wydawca: Denis Pokropski, lic. filozofii (Uniwersytet Wrocławski, 2019), student studiów II stopnia, Kolegium Międzydziedzinowych Studiów Indywidualnych (KMSI), Uniwersytet Wrocławski, kierunek wiodący komunikacja wizerunkowa, druga dyscyplina kulturoznawstwo, kontakt: 285421@student.uwr.edu.pl. Pakiet przenosi metodę KAIWA do Google Gemini (Skills i Gems to zapisane w Gemini stałe instrukcje, które można wywołać w rozmowie, oraz dowolny czat Gemini z załącznikami).

## Pobranie pakietu

Dla skilla Gemini otwórz stronę pakietu https://mentalping-ops.github.io/KAIWA-SUITE/, naciśnij przycisk pobierania na karcie „Gemini” i wgraj ZIP taki, jaki jest (droga 2). Strona pakietu udostępnia dla Gemini tylko ten ZIP ze skillem. Pozostałe drogi wymagają plików pakietu: pobierz `KAIWA-SUITE-gemini-<wersja>.zip` z wydań pod adresem https://github.com/mentalpinG-Ops/KAIWA-SUITE/releases i rozpakuj do wybranego folderu. Wszystkie ścieżki w tej instrukcji zaczynają się w tym folderze.

## Czego potrzebujesz

1. Konto Google z dostępem do Google Gemini (konto prywatne od 18 lat, konto z subskrypcją Google AI lub konto uczelniane/służbowe Google Workspace, rodzaje kont niesprawdzone).
2. Około pięciu minut na konfigurację (albo jednej minuty w trybie samego czatu z załącznikiem).
3. Python 3.8 lub nowszy tylko wtedy, gdy chcesz sprawdzać pliki na własnym komputerze. To jest opcjonalne.

## Wybór drogi (według praktyki i rodzaju konta)

Google Gemini obsługuje cztery drogi użycia, dopasowane do ustawień włączonych na koncie:

1. **Droga 1, czat z załącznikiem (bez konfiguracji, niesprawdzone w Gemini):** Dołączasz do nowej rozmowy plik `2-agents/gemini/setup-dialog.md` i piszesz „start”. Asystent prowadzi cię przez wybór modułu i daje gotowy tekst do wklejenia.
2. **Droga 2, Skill lub Gem (stała konfiguracja bez powtarzania instrukcji):**
   - **Konta prywatne od 18 lat (Gemini web/app):** Pobierz `KAIWA-SUITE-gemini-skill-<wersja>.zip` ze strony pakietu. W aplikacji Gemini w przeglądarce otwórz **Skills**, wybierz **Erstellen** (Utwórz) i **Hochladen** (Wgraj), wskaż ZIP i zakończ przyciskiem **Erstellen**. Google przyjmuje plik `SKILL.md`, folder albo ZIP z `SKILL.md` w głównym folderze, do 100 MB (strona pomocy Google o Skills, odczytana 25.11.2026). Skill zawiera cztery moduły, 16 ram i protokoły, bez skryptów. Stan testów: na pliku o tej samej strukturze co ten ZIP wydawca sprawdził wgranie, aktywację i moduł analizy (zgłoszone 26.11.2026). ZIP z późniejszymi poprawkami nie był jeszcze testowany. We wcześniejszym teście (25.11.2026, konto Google Pro) ZIP ze skillem został przyjęty (nazwa `kaiwa-suite`), skill był aktywny i wywołany, sesja strumienia ruszyła. Zakończenie sesji strumienia, mapa kontekstu i moduł źródeł nie są sprawdzone.
   - **Konta uczelniane i służbowe Google Workspace (tam, gdzie działają Gems):** Wybierz **Eksploruj Gems** (nazwa menu niesprawdzona), kliknij **Nowy Gem** (polska nazwa niesprawdzona, po angielsku „New Gem“), wklej nazwę, opis i instrukcje z wybranego folderu (`2-agents/gemini/stream/`, `2-agents/gemini/map/`, `2-agents/gemini/analysis/`, `2-agents/gemini/sources/`).
3. **Droga 3, podłączenie folderu Google Drive (Workspace / połączone aplikacje):** Jeśli na koncie masz włączone rozszerzenie Google Workspace, możesz trzymać `method/protocols/` i `method/prompts/` na Dysku Google i odwoływać się do nich w rozmowie bez ponownego wgrywania (niesprawdzone).
4. **Droga 4, praca lokalna bez AI lub weryfikacja skrótów:** Te same skrypty z folderu `tools/` (`dictation_ledger.py`, `context.py`, `search.py`) oraz arkusze w `4-without-ai/registers.xlsx` sprawdzają wyniki poza Gemini.

## Szybka konfiguracja Skill / Gem (cztery moduły)

Każdy moduł ma własny podfolder w `2-agents/gemini/` z dwoma plikami: `SKILL.md` z polami konfiguracyjnymi oraz `INSTRUCTIONS.txt` z pełną instrukcją.

Czy Gemini wykonuje kod: w teście na koncie Google Pro 25.11.2026 sam Gemini powiedział, że w czacie ze skillem nie ma interpretera Pythona. To jest wypowiedź modelu, niesprawdzona niezależnie. Może się różnić zależnie od konta, modelu i ustawień. Twój pierwszy test pokaże, co robi twoje konto.

| Moduł | Folder | Wymagany interpreter kodu | Stan / status |
|---|---|---|---|
| KAIWA: strumień świadomości | `2-agents/gemini/stream/` | tak, do skrótów SHA-256 i pliku `.xlsx`, ale Gemini zgłosił brak interpretera (wypowiedź modelu, niesprawdzona) | skill wgrany i wywołany, sesja rozpoczęta, koniec sesji bez kodu poprawiony w `stream/INSTRUCTIONS.txt` i niesprawdzony ponownie, poza tym wersja robocza |
| KAIWA: mapa kontekstu | `2-agents/gemini/map/` | tak, do walidacji `kontekst-1`, układu pliku mapy z `1-start/context.pl.md` i `.xlsx`, ale Gemini zgłosił brak interpretera (wypowiedź modelu, niesprawdzona) | wersja robocza, nieprzetestowana w Gemini, przypadek bez kodu dodany w `map/INSTRUCTIONS.txt` |
| KAIWA: analiza | `2-agents/gemini/analysis/` | nie | sprawdzona przez wydawcę w skillu, na pliku o tej samej strukturze co ZIP ze skillem (zgłoszone 26.11.2026), ZIP z późniejszymi poprawkami nietestowany, poza tym wersja robocza |
| KAIWA: źródła | `2-agents/gemini/sources/` | opcjonalnie (do eksportu `.xlsx`) | wersja robocza, nieprzetestowana w Gemini |

### Kroki dla jednego modułu (Skill lub Gem)

1. Otwórz Gemini w przeglądarce (`gemini.google.com`).
2. W sekcji **Skills** (konta prywatne) albo **Gems** (konta Workspace) utwórz nowy wpis.
3. Skopiuj nazwę i opis z pliku `SKILL.md` w wybranym podfolderze. Jeśli Gemini pozwala ustawić ikonę, użyj pliku `design/logo/kaiwa-icon-192.png` (nie sprawdzono w Gemini).
4. Wklej całą treść pliku `INSTRUCTIONS.txt` do pola instrukcji. Instrukcja strumienia świadomości (`stream/INSTRUCTIONS.txt`) jest po angielsku i tak zostaje, bo to tekst dla modelu (prompt), nie dla czytelnika. Powstała z instrukcji Copilot i na tej platformie nie była testowana. Instrukcja każe agentowi odpowiadać w języku użytkownika, ale jej stałe krótkie odpowiedzi są po angielsku.
5. W wiedzy (Knowledge) nie musisz nic dodawać na stałe: pliki z `method/prompts/`, dyktaty i mapę dołączasz bezpośrednio do konkretnej rozmowy.
6. Zapisz konfigurację.

## Format przyjętego pakietu skilla

**Zaobserwowano na jednym pliku na jednym koncie. Dla innych kont nie sprawdzono.** 26.11.2026 wydawca przekazał plik ZIP jako wersję skilla, którą udało się wgrać. Następnie plik odczytano na komputerze. Nie zapisano, gdzie i w jaki sposób go wgrano, jakiego rodzaju było to konto ani jakim programem plik zbudowano. Samego wgrywania nie obserwowano podczas tego sprawdzenia. Przyjęcie pliku nic nie mówi o tym, jak skill zachowuje się w rozmowie.

Co zawiera plik:

| Cecha | Wartość |
|---|---|
| Rozmiar i SHA-256 | 577 078 bajtów, `c43e97a228431043c304724a4de383d57f4d69ce84305822a0bda17338e06d43` |
| Wpisy | 42: 31 plików i 11 wpisów folderów |
| Po rozpakowaniu | 571 266 bajtów, największy plik `method/prompts/framework-catalog.md` (54 948 bajtów) |
| Układ | bez folderu nadrzędnego. W głównym folderze: `SKILL.md`, `DISCLOSURE.md`, `LICENSE-COMMERCIAL.md`, `LICENSE.txt`, `kaiwa-icon-192.png` oraz foldery `analysis/`, `map/`, `method/`, `sources/`, `stream/` |
| `SKILL.md` | jeden, w głównym folderze. Nagłówek YAML ma dokładnie dwa pola: `name` (`kaiwa-suite`) i `description` (368 znaków) |
| Typy plików | 25 `.md`, 5 `.txt`, 1 `.png` (192 × 192 piksele, 10 693 bajty, te same bajty co `design/logo/kaiwa-icon-192.png`) |
| Pliki tekstowe | UTF-8 bez znacznika BOM, końce wierszy LF, podział wiersza na końcu pliku |
| Nazwy | tylko litery łacińskie bez znaków diakrytycznych, cyfry, `.`, `-`, `_` i `/`. Najdłuższa ścieżka ma 57 znaków, nad plikiem są najwyżej trzy poziomy folderów |
| Wpisy ZIP | zapisane bez kompresji, system tworzący 0, wersja tworząca 2.0, wersja wymagana 1.0, wszystkie bity flag 0 (flaga UTF-8 nieustawiona), atrybuty zewnętrzne 0 dla plików i `0x10` dla folderów, bez pól dodatkowych, bez komentarzy, bez ZIP64, jeden znacznik czasu dla wszystkich wpisów (25.11.2026, 22:50:12, bez strefy czasowej) |

**Pakiet budowany przez skrypt ma tę formę.** `tools/release.py` buduje ZIP ze skillem z tymi samymi ścieżkami w tej samej kolejności i tymi samymi wartościami w nagłówkach ZIP, razem z ikoną z `design/logo/kaiwa-icon-192.png`. Od wersji 0.2.3 zbudowany pakiet zawiera sześć dodatkowych plików ram w `method/prompts/philosophical/`, których nie było w obserwowanym pliku, 48 wpisów zamiast 42. Formę docelową zapisano w `release/gemini-skill-struktur.json`, bez treści plików, a test porównuje z nią zbudowany pakiet. Zbudowany ZIP różni się od obserwowanego pliku tymi sześcioma plikami, czterema tekstami zmienionymi później (`SKILL.md`, `analysis/INSTRUCTIONS.txt`, `sources/INSTRUCTIONS.txt`, `stream/INSTRUCTIONS.txt`), a przez to także rozmiarem i sumą kontrolną, oraz znacznikiem czasu, który pochodzi z commitu. ZIP z poprawionymi tekstami nie został jeszcze wgrany do Gemini. Pozostałe pakiety KAIWA są budowane tak jak wcześniej.

**Czego to nie pokazuje.** Jeden przyjęty plik nie mówi, które z tych cech są potrzebne do wgrania, ani nie pokazuje, że plik o innych cechach zostanie odrzucony.

Google wymienia obsługiwane typy plików, wśród nich pliki graficzne, oraz wymaga pliku `SKILL.md` w głównym folderze i łącznie najwyżej 100 MB: [pomoc Google o Skills](https://support.google.com/gemini/answer/17094296?hl=en) (po angielsku, odczytana 26.11.2026).

## Pierwszy test

1. Otwórz skonfigurowany Skill/Gem (albo nowy czat z dołączonym `2-agents/gemini/setup-dialog.md`) i napisz „start”.
2. W modułach **strumień świadomości** i **mapa kontekstu** instrukcje każą Geminiemu uruchomić krótki kod Python i wypisać „OK”. Jeśli Gemini nie ma interpretera, jak zgłosił 25.11.2026 (wypowiedź modelu, niesprawdzona niezależnie), musi powiedzieć, że ten czat nie liczy skrótów. Nie wolno mu wypisać „OK” ani wymyślić skrótu.
3. Jeśli w twoim kraju lub na koncie uczelnianym wykonywanie kodu jest wyłączone, Gemini musi ostrzec, że ten czat nie liczy skrótów. Nie powstaje wtedy plik i Gemini nie może twierdzić, że cokolwiek zapisano (zob. punkt 4). Nie wolno mu wtedy wymyślać skrótów.
4. Napisz dwa zdania testowe, a potem „koniec”. Z kodem sprawdź, czy pojawia się lista tematów, plik `.xlsx` do pobrania oraz wiersz „Narzędzie” i stopka wersji. Bez kodu nie ma pliku: strumień daje tabelę Markdown z dosłownymi tekstami i wiersz, że nie powstał plik ani skrót, mapa niczego nie zapisuje.

## Ostrzeżenia dotyczące użycia i ograniczenia platformy

1. **Dostępność funkcji według kraju i rodzaju konta:** W części krajów (m.in. w EOG/UE) oraz na wybranych kontach uczelnianych Google Workspace niektóre funkcje Gemini (np. Skills, udostępnianie Skills, połączenie z Dyskiem Google lub wykonywanie kodu) mogą być wyłączone z powodów regulacyjnych lub administracyjnych (niesprawdzone). Wtedy użyj drogi 1 (załącznik w czacie) lub drogi zapasowej w `4-without-ai/README.pl.md`.
2. **Rozdzielenie Gemini web i panelu bocznego Workspace:** Instrukcje zapisane w aplikacji Gemini i personalizacja w panelu bocznym Dokumentów/Dysku Google nie synchronizują się automatycznie (niesprawdzone).
3. **Brak automatycznego zapisu na Dysk Google z interpretera kodu:** W odróżnieniu od testowanego konta Microsoft 365 Copilot, pliki `.xlsx` wygenerowane kodem w Gemini są dostępne bezpośrednio do pobrania w oknie rozmowy (niesprawdzone). Zapisz je ręcznie w swoim folderze roboczym (np. `KAIWA/`).
4. **Długa sesja:** Po dwudziestu wpisach w strumieniu świadomości zakończ sesję i rozpocznij nową, aby uniknąć utraty dosłowności.
5. **Skrót SHA-256 nie dowodzi wierności przepisania:** Skrót potwierdza tylko, że tekst w pliku `.xlsx` nie zmienił się po zapisie. Skrót „sha256” liczony jest po ujednoliceniu znaków (NFC), odstępów i podziałów wierszy, więc nie wykrywa zmian samych odstępów ani podziałów wierszy. Drugi skrót „sha256_raw” liczony jest z dokładnych bajtów tekstu. Porównany ręcznie z tekstem pokazuje także takie zmiany, sprawdzenie w agencie porównuje tylko „sha256”. Przeczytaj wygenerowany plik raz po zakończeniu sesji.
6. **Zgłoszony brak interpretera, zachowanie skilla:** W teście 25.11.2026 (konto Google Pro) Gemini powiedział, że w czacie ze skillem nie ma interpretera Pythona (wypowiedź modelu, niesprawdzona niezależnie). Na końcu sesji strumienia napisał wtedy pseudokod i stwierdził, że eksport i rejestr są przechowywane na Dysku Google. Instrukcje tego zabraniają. Od tego czasu strumień i mapa nazywają przypadek bez kodu (tabela z dosłownymi tekstami albo brak zapisu, jeden wiersz, że nie powstał plik ani skrót, nigdy twierdzenie, że coś zapisano). Poprawione w tekście i niesprawdzone ponownie w Gemini.

## Sprawdzanie na własnym komputerze

- Dziennik w Markdown: `python tools/dictation_ledger.py init <folder>`, `scan <folder>`, `verify <folder>`.
- Mapa kontekstu: `python tools/context.py sprawdz <plik mapy>` (wymaga `openpyxl`).
- Wyszukiwanie otwarte: `python tools/search.py "hasło" --csv wynik.csv`.

## Zasady uczelni

Zanim użyjesz zapisanych tekstów w pracy zaliczeniowej, sprawdź zasady swojej uczelni i prowadzącego dotyczące korzystania z AI.

## Uwagi do testu

Kontakt do zgłaszania uwag: Denis Pokropski, 285421@student.uwr.edu.pl.

KAIWA SUITE · 26.01 · wersja 0.2.3 · wersja robocza / draft
