# KAIWA: instrukcja konfiguracji (Google Gemini)

<picture><source media="(prefers-color-scheme: dark)" srcset="../../design/logo/kaiwa-logo-hell.svg"><img src="../../design/logo/kaiwa-logo.svg" alt="KAIWA" width="240"></picture>

**Języki:** [English](setup.en.md) · [Polski](setup.pl.md) · [Deutsch](setup.de.md)

Produkt 26.01, wersja 0.2.3 (robocza), 07.12.2026. Nie wydana. Wydawca: Denis Pokropski, lic. filozofii (Uniwersytet Wrocławski, 2019), student studiów II stopnia, Kolegium Międzydziedzinowych Studiów Indywidualnych (KMSI), Uniwersytet Wrocławski, kierunek wiodący komunikacja wizerunkowa, druga dyscyplina kulturoznawstwo, kontakt: zob. [stronę pakietu](https://mentalping-ops.github.io/KAIWA-SUITE/index.pl.html). Pakiet przenosi metodę KAIWA do Google Gemini (Skills i Gems to zapisane w Gemini stałe instrukcje, które można wywołać w rozmowie, oraz dowolny czat Gemini z załącznikami).

## Pobranie pakietu

Dla skilla Gemini otwórz stronę pakietu https://mentalping-ops.github.io/KAIWA-SUITE/index.pl.html, naciśnij przycisk pobierania na karcie „Gemini” i wgraj ZIP taki, jaki jest (droga 2). Strona pakietu udostępnia dla Gemini tylko ten ZIP ze skillem. Pozostałe drogi wymagają plików pakietu: pobierz `KAIWA-SUITE-gemini-pl-<wersja>.zip` z wydań pod adresem https://github.com/mentalpinG-Ops/KAIWA-SUITE/releases i rozpakuj do wybranego folderu. Wszystkie ścieżki w tej instrukcji zaczynają się w tym folderze.

## Czego potrzebujesz

1. Konto Google z dostępem do Google Gemini (konto prywatne od 18 lat, konto z subskrypcją Google AI lub konto uczelniane/służbowe Google Workspace, rodzaje kont niesprawdzone).
2. Około pięciu minut na konfigurację (albo jednej minuty w trybie samego czatu z załącznikiem).
3. Python 3.8 lub nowszy tylko wtedy, gdy chcesz sprawdzać pliki na własnym komputerze. To jest opcjonalne.

## Wybór drogi (według praktyki i rodzaju konta)

Google Gemini obsługuje cztery drogi użycia, dopasowane do ustawień włączonych na koncie:

1. **Droga 1, czat z załącznikiem (bez konfiguracji, niesprawdzone w Gemini):** Dołączasz do nowej rozmowy plik `2-agents/gemini/setup-dialog.md` i piszesz „start”. Asystent prowadzi cię przez wybór modułu i daje gotowy tekst do wklejenia.
2. **Droga 2, Skill lub Gem (stała konfiguracja bez powtarzania instrukcji):**
   - **Konta prywatne od 18 lat (Gemini web/app):** Pobierz `KAIWA-SUITE-gemini-skill-pl-<wersja>.zip` ze strony pakietu. W aplikacji Gemini w przeglądarce otwórz **Skills**, wybierz **Create** (Utwórz) i **Upload** (Wgraj), wskaż ZIP i zakończ przyciskiem **Create**. Google przyjmuje plik `SKILL.md`, folder albo ZIP z `SKILL.md` w głównym folderze, do 100 MB (strona pomocy Google o Skills, odczytana 25.11.2026). Skill zawiera cztery moduły, 16 ram i protokoły, bez skryptów. Sprawdzono (listopad 2026): wgranie, aktywację i analizę na skillu o tej samej strukturze oraz początek sesji strumienia we wcześniejszej wersji. Nie sprawdzono: zakończenia sesji strumienia, mapy kontekstu, źródeł, drogi przez Gem.
   - **Konta uczelniane i służbowe Google Workspace (tam, gdzie działają Gems):** Wybierz **Eksploruj Gems** (nazwa menu niesprawdzona), kliknij **Nowy Gem** (polska nazwa niesprawdzona, po angielsku „New Gem”), wklej nazwę, opis i instrukcje z wybranego folderu (`2-agents/gemini/stream/`, `2-agents/gemini/map/`, `2-agents/gemini/analysis/`, `2-agents/gemini/sources/`).
3. **Droga 3, podłączenie folderu Google Drive (Workspace / połączone aplikacje):** Jeśli na koncie masz włączone rozszerzenie Google Workspace, możesz trzymać `method/protocols/` i `method/prompts/` na Dysku Google i odwoływać się do nich w rozmowie bez ponownego wgrywania (niesprawdzone).
4. **Droga 4, praca lokalna bez AI lub weryfikacja skrótów:** Te same skrypty z folderu `tools/` (`dictation_ledger.py`, `context.py`, `search.py`) oraz arkusze w `4-without-ai/registers.xlsx` sprawdzają wyniki poza Gemini.

## Szybka konfiguracja Skill / Gem (cztery moduły)

Każdy moduł ma własny podfolder w `2-agents/gemini/` z dwoma plikami: `SKILL.md` z polami konfiguracyjnymi oraz `INSTRUCTIONS.txt` z pełną instrukcją.

Czy Gemini wykonuje kod: Gemini zgłosił brak interpretera, powiedział, że w czacie ze skillem nie może wykonywać kodu (wypowiedź modelu, niesprawdzona niezależnie). Wtedy nie ma skrótów ani pliku Excel. Nie polegaj na twierdzeniu, że coś zapisano. Może się różnić zależnie od konta, modelu i ustawień. Twój pierwszy test pokaże, co robi twoje konto.

| Moduł | Folder | Wymagany interpreter kodu | Stan / status |
|---|---|---|---|
| KAIWA: strumień świadomości | `2-agents/gemini/stream/` | tak, do skrótów SHA-256 i pliku `.xlsx`, ale Gemini zgłosił brak interpretera (wypowiedź modelu, niesprawdzona) | wersja robocza, sprawdzono tylko początek sesji (wcześniejsza wersja), zakończenia sesji nie sprawdzono |
| KAIWA: mapa kontekstu | `2-agents/gemini/map/` | tak, do walidacji `kontekst-1`, układu pliku mapy z `1-start/context.pl.md` i `.xlsx`, ale Gemini zgłosił brak interpretera (wypowiedź modelu, niesprawdzona) | wersja robocza, nieprzetestowana w Gemini |
| KAIWA: analiza | `2-agents/gemini/analysis/` | nie | wersja robocza, sprawdzona na skillu o tej samej strukturze |
| KAIWA: źródła | `2-agents/gemini/sources/` | opcjonalnie (do eksportu `.xlsx`) | wersja robocza, nieprzetestowana w Gemini |

### Kroki dla jednego modułu (Skill lub Gem)

1. Otwórz Gemini w przeglądarce (`gemini.google.com`).
2. W sekcji **Skills** (konta prywatne) albo **Gems** (konta Workspace) utwórz nowy wpis.
3. Skopiuj nazwę i opis z pliku `SKILL.md` w wybranym podfolderze. Jeśli Gemini pozwala ustawić ikonę, użyj pliku `design/logo/kaiwa-icon-192.png` (nie sprawdzono w Gemini).
4. Wklej całą treść pliku `INSTRUCTIONS.txt` do pola instrukcji. Instrukcja strumienia świadomości (`stream/INSTRUCTIONS.txt`) jest po angielsku i tak zostaje, bo to tekst dla modelu (prompt), nie dla czytelnika. Powstała z instrukcji Copilot i na tej platformie nie była testowana. Instrukcja każe agentowi odpowiadać w języku użytkownika, ale jej stałe krótkie odpowiedzi są po angielsku.
5. W wiedzy (Knowledge) nie musisz nic dodawać na stałe: pliki z `method/prompts/`, dyktaty i mapę dołączasz bezpośrednio do konkretnej rozmowy.
6. Zapisz konfigurację.

## Format pakietu skilla

ZIP ze skillem nie ma folderu nadrzędnego. `SKILL.md` leży w głównym folderze, obok plików licencji, ikony oraz folderów `analysis/`, `map/`, `method/`, `sources/` i `stream/`.

Google wymienia obsługiwane typy plików, wśród nich pliki graficzne, oraz wymaga pliku `SKILL.md` w głównym folderze i łącznie najwyżej 100 MB: [pomoc Google o Skills](https://support.google.com/gemini/answer/17094296?hl=en) (po angielsku, odczytana 26.11.2026).

## Pierwszy test

1. Otwórz skonfigurowany Skill/Gem (albo nowy czat z dołączonym `2-agents/gemini/setup-dialog.md`) i napisz „start”.
2. W modułach **strumień świadomości** i **mapa kontekstu** instrukcje każą Geminiemu uruchomić krótki kod Python i wypisać „OK”. Jeśli Gemini nie ma interpretera (sam to zgłosił, wypowiedź modelu, niesprawdzona niezależnie), musi powiedzieć, że ten czat nie liczy skrótów. Nie wolno mu wypisać „OK” ani wymyślić skrótu.
3. Jeśli w twoim kraju lub na koncie uczelnianym wykonywanie kodu jest wyłączone, Gemini musi ostrzec, że ten czat nie liczy skrótów. Nie powstaje wtedy plik i Gemini nie może twierdzić, że cokolwiek zapisano (zob. punkt 4). Nie wolno mu wtedy wymyślać skrótów.
4. Napisz dwa zdania testowe, a potem „koniec”. Z kodem sprawdź, czy pojawia się lista tematów, plik `.xlsx` do pobrania oraz wiersz „Narzędzie” i stopka wersji. Bez kodu nie ma pliku: strumień daje tabelę Markdown z dosłownymi tekstami i wiersz, że nie powstał plik ani skrót, mapa niczego nie zapisuje.

## Ostrzeżenia dotyczące użycia i ograniczenia platformy

1. **Dostępność funkcji według kraju i rodzaju konta:** W części krajów oraz na wybranych kontach uczelnianych Google Workspace niektóre funkcje Gemini (np. Skills, udostępnianie Skills, połączenie z Dyskiem Google lub wykonywanie kodu) mogą być wyłączone z powodów regulacyjnych lub administracyjnych (niesprawdzone). Wtedy użyj drogi 1 (załącznik w czacie) lub drogi zapasowej w `4-without-ai/README.pl.md`.
2. **Rozdzielenie Gemini web i panelu bocznego Workspace:** Instrukcje zapisane w aplikacji Gemini i personalizacja w panelu bocznym Dokumentów/Dysku Google nie synchronizują się automatycznie (niesprawdzone).
3. **Brak automatycznego zapisu na Dysk Google z interpretera kodu:** Pliki `.xlsx` wygenerowane kodem w Gemini pobiera się bezpośrednio z okna rozmowy (niesprawdzone). Zapisz je ręcznie w swoim folderze roboczym (np. `KAIWA/`).
4. **Długa sesja:** Po dwudziestu wpisach w strumieniu świadomości zakończ sesję i rozpocznij nową, aby uniknąć utraty dosłowności.
5. **Skrót SHA-256 nie dowodzi wierności przepisania:** Skrót potwierdza tylko, że tekst w pliku `.xlsx` nie zmienił się po zapisie. Skrót „sha256” liczony jest po ujednoliceniu znaków (NFC), odstępów i podziałów wierszy, więc nie wykrywa zmian samych odstępów ani podziałów wierszy. Drugi skrót „sha256_raw” liczony jest z dokładnych bajtów tekstu. Porównany ręcznie z tekstem pokazuje także takie zmiany, sprawdzenie w agencie porównuje tylko „sha256”. Przeczytaj wygenerowany plik raz po zakończeniu sesji.
6. **Zgłoszony brak interpretera, zachowanie skilla:** Gemini zgłosił, że w czacie ze skillem nie może wykonywać kodu (wypowiedź modelu, niesprawdzona niezależnie). Wtedy nie ma skrótów ani pliku Excel. Instrukcje strumienia i mapy nazywają przypadek bez kodu (tabela z dosłownymi tekstami albo brak zapisu, jeden wiersz, że nie powstał plik ani skrót, nigdy twierdzenie, że coś zapisano). Nie polegaj na twierdzeniu, że coś zapisano.

## Sprawdzanie na własnym komputerze

- Dziennik w Markdown: `python tools/dictation_ledger.py init <folder>`, `scan <folder>`, `verify <folder>`.
- Mapa kontekstu: `python tools/context.py sprawdz <plik mapy>` (wymaga `openpyxl`).
- Wyszukiwanie otwarte: `python tools/search.py "hasło" --csv wynik.csv`.

## Zasady uczelni

Zanim użyjesz zapisanych tekstów w pracy zaliczeniowej, sprawdź zasady swojej uczelni i prowadzącego dotyczące korzystania z AI.

## Uwagi do testu

Uwagi są mile widziane: który asystent, co działało, a co nie. Napisz na adres **mentalpingoperator@gmail.com** z tematem „KAIWA feedback”.

KAIWA SUITE · 26.01 · wersja 0.2.3 · wersja robocza
