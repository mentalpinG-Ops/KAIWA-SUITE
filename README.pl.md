# KAIWA

<picture><source media="(prefers-color-scheme: dark)" srcset="design/logo/kaiwa-logo-hell.svg"><img src="design/logo/kaiwa-logo.svg" alt="KAIWA" width="240"></picture>

**Języki:** [English](https://github.com/mentalpinG-Ops/KAIWA-SUITE/blob/main/README.md) · Polski · [Deutsch](https://github.com/mentalpinG-Ops/KAIWA-SUITE/blob/main/README.de.md)

**Strona pakietu:** [https://mentalping-ops.github.io/KAIWA-SUITE/index.pl.html](https://mentalping-ops.github.io/KAIWA-SUITE/index.pl.html)

**Pierwszy kontakt:** [https://mentalping-ops.github.io/KAIWA-SUITE/1-start/first-contact.pl.html](https://mentalping-ops.github.io/KAIWA-SUITE/1-start/first-contact.pl.html)

**Pobieranie:** Od wersji 0.2.3 każdy plik ZIP jest po angielsku, po polsku i po niemiecku: `KAIWA-SUITE-<pakiet>-<en|pl|de>-<wersja>.zip`. Dla każdego dostawcy [strona pakietu](https://mentalping-ops.github.io/KAIWA-SUITE/index.pl.html) udostępnia jeden pakiet: `copilot`, `gemini-skill`, `chatgpt-plugin`, `claude`, a do pracy bez AI `any`. Pozostałe pakiety są tylko w [wydaniach](https://github.com/mentalpinG-Ops/KAIWA-SUITE/releases). Kroki dla każdego asystenta: `get/copilot.pl.html`, `get/gemini.pl.html`, `get/chatgpt.pl.html`, `get/claude.pl.html` na stronie pakietu.

Kit for Academic Inquiry With AI. Po japońsku *kaiwa* znaczy rozmowa.

Produkt 26.01, wersja 0.2.3 (robocza), jeszcze nie wydana. Ostatnia wydana wersja robocza to 0.2.2 (wydanie v0.2.2 na GitHub, 25.11.2026).
Wydawca: Denis Pokropski, lic. filozofii (Uniwersytet Wrocławski, 2019), student studiów II stopnia, Kolegium Międzydziedzinowych Studiów Indywidualnych (KMSI), Uniwersytet Wrocławski, kierunek wiodący komunikacja wizerunkowa, druga dyscyplina kulturoznawstwo. Kontakt: 285421@student.uwr.edu.pl.

Pakiet do przetestowania metody pracy z AI w naukach humanistycznych i społecznych: myśli mówione na głos zapisuje się dosłownie ze skrótem SHA-256 (skrót nie dowodzi wierności przepisania, zob. setup), tematy z dyktatów tworzą mapę kontekstu, artefakty analizuje się po triażu (wstępnym rozpoznaniu, czym jest artefakt i które ramy do niego pasują) według deklarowanych ram (opisanych z góry sposobów analizy), literaturę szuka się w otwartym dostępie z poziomem weryfikacji każdego trafienia.

## Agenci Copilot

| Folder | Agent |
|---|---|
| `2-agents/copilot/stream/` | KAIWA: strumień świadomości |
| `2-agents/copilot/map/` | KAIWA: mapa kontekstu |
| `2-agents/copilot/analysis/` | KAIWA: analiza (triaż, dalszy krok, język wyniku i kontekst kulturowy, ramy, blok kontroli kulturowej) |
| `2-agents/copilot/sources/` | KAIWA: źródła (otwarty dostęp) |

Konfiguracja: `1-start/setup.pl.md` (wszyscy czterej agenci).

**Stan testów (wersja robocza).** Wypróbowano (październik i listopad 2026, konto uczelniane): tworzenie agenta i pierwszy test agenta strumienia bez protokołu. Nie próbowano: mapy kontekstu, analizy i źródeł w tej postaci. Uwaga: dla mapy kontekstu wiarygodne jest tylko sprawdzenie na własnym komputerze, a pliki Excel noszą imię i nazwisko właściciela konta.

## Moduły Gemini

| Folder | Moduł |
|---|---|
| `2-agents/gemini/` | Te same cztery moduły dla Google Gemini, z plikami `2-agents/gemini/setup.pl.md`, `setup-dialog.md` i `SKILL.md` |

**Stan testów (wersja robocza).** Wypróbowano (listopad 2026): przesłanie, aktywację i analizę ze skillem o tej samej budowie oraz start sesji strumienia we wcześniejszej wersji. Nie próbowano: zakończenia sesji strumienia, mapy kontekstu, źródeł, drogi przez Gem. Uwaga: Gemini podał, że w czacie ze skillem nie może uruchamiać kodu (to wypowiedź modelu). Wtedy nie ma skrótów ani pliku Excel. Nie polegaj na zapewnieniu, że coś zostało zapisane.

## Wtyczka i projekty ChatGPT

| Folder | Wtyczka albo projekt |
|---|---|
| `2-agents/chatgpt/plugin/` | Cztery moduły jako jedna wtyczka ChatGPT z czterema skillami, dostępna w każdym czacie konta, budowa: `python tools/chatgpt_plugin.py` |
| `2-agents/chatgpt/` | Te same cztery moduły jako projekty ChatGPT (konto Go), z plikiem `2-agents/chatgpt/setup.pl.md`, w każdym folderze `PROJECT.md`, `INSTRUCTIONS.txt` i `files.txt` |

**Stan testów (wersja robocza).** Wypróbowano (listopad 2026, konto ChatGPT Go): instalację wtyczki i znalezienie jej w menu plusa z ikoną oraz analizę we wcześniejszej wersji. W tych przebiegach analiza nie trzymała się wszystkich zasad: brakowało obrazu menu, pominięto krok, kontekst nie został przejęty dosłownie, ramę zastosowano bez jej pełnego tekstu. Instrukcje potem poprawiono i nie uruchomiono ich ponownie. Nie próbowano: strumienia świadomości, mapy kontekstu, źródeł, zestawu projektowego, czterech projektów. Uwaga: sprawdź każdy plik i każdy skrót, który tworzy ChatGPT.

## Projekty i skille Claude

| Folder | Projekt albo skill |
|---|---|
| `2-agents/claude/` | Te same cztery moduły jako projekty w claude.ai (w przeglądarce, aplikacja desktopowa niesprawdzona) oraz jako skille w Claude Code (`2-agents/claude/code/kaiwa-*/SKILL.md`), z plikiem `2-agents/claude/setup.pl.md`, w każdym folderze `PROJECT.md`, `INSTRUCTIONS.txt` i `files.txt` |

**Stan testów (wersja robocza).** Nie wypróbowano w Claude.

## Pozostałe pliki

| Plik albo folder | Treść |
|---|---|
| `index.html`, `get/` | Strona pakietu (GitHub Pages) z kartą pobierania dla każdego dostawcy i stroną kroków dla każdego asystenta. Osobna strona dla każdego języka: `index.html`, `index.pl.html`, `index.de.html` oraz `get/<name>.html`, `get/<name>.pl.html`, `get/<name>.de.html` |
| `1-start/first-contact.pl.html` | Strona pierwszego kontaktu w systemie wizualnym |
| `1-start/context.pl.md` | Mapa kontekstu: opis metody |
| `3-templates/research-problem-card.pl.md` | Karta problemu badawczego: osiem pól i lista kryteriów |
| `3-templates/after-triage.pl.md` | Po triażu: dalszy krok i język wyniku, z tekstem do wklejenia |
| `3-templates/cultural-check.pl.md` | Kontrola kulturowa: pytanie o kontekst, blok na końcu wyniku, lista kontrolna, tekst do wklejenia |
| `3-templates/tool-disclosure.pl.md` | Ujawnienie narzędzia: platforma, model, liczba uruchomień kodu, nakład, z listą kontrolną |
| `method/prompts/` | Triaż, katalog ram i 16 ram katalogu (kulturoznawcze, nauk społecznych, filozoficzne), kopie z prompt-library (mentalpinG-Ops, CC BY-SA 4.0) |
| `method/protocols/` | Osiem protokołów humanities-ai-methodology (Denis Pokropski, CC BY-SA 4.0) |
| `4-without-ai/` | Protokoły w Word i Excel bez AI: instrukcja `README.pl.md`, rejestry `registers.pl.xlsx` |
| `4-without-ai/kaiwa-template.pl.docx` | Szablon Word z formatami KAIWA SUITE (kolory, czcionka, nagłówek, stopka z ⟨commit⟩), budowany przez `tools/office.py` |
| [`DISCLOSURE.pl.md`](DISCLOSURE.pl.md) | Ujawnienie narzędzi AI użytych przy powstaniu pakietu, wersja robocza |
| `design/logo/` | Logo KAIWA „K.”: znak K z kwadratem, napis KAIWA i podpis, domyślnie czarno-białe, do wyboru tryby spectrum i SHIFT, wskaźnik stanu w kwadracie (`status/`, `tools/logo_status.py`) |
| `design/design-system/` | System wizualny KAIWA SUITE (Claude Design): tokeny i manifest, licencja czcionki warp do wyjaśnienia |
| `design/video-prompt.pl.md` | Blok do filmów 10 s w Gemini: kolory, opis znaku, ruch |
| `release/`, `tools/release.py` | Zestaw plików ZIP wydania (`release/sets.json`) i skrypt, który je buduje, zob. `release/README.md` |
| `tools/` | Skrypty Python, opcjonalne, tylko w pełnym pakiecie. Wydanie bez skryptów ich nie zawiera, wtedy pomiń wszystkie wskazówki do `tools/` |
| `tools/dictation_ledger.py` | Rejestr skrótów dla dziennika w Markdown |
| `tools/context.py` | Sprawdzenie pliku mapy, wymaga openpyxl |
| `tools/search.py` | Szukanie w OpenAlex, Crossref i DOAJ (otwarte katalogi publikacji naukowych), tylko biblioteka standardowa |
| `tools/office.py` | Buduje rejestry Excel (wymaga openpyxl) i szablon Word (wymaga python-docx) w `4-without-ai/` |
| `tools/pdf.py` | Buduje PDF dokumentów pakietu (lista w skrypcie) w systemie wizualnym KAIWA SUITE do `dist/pdf/` (poza repozytorium), potrzebuje plików markdown pakietu i przeglądarki Edge albo Chrome |
| `tools/test_package.py` | Testy pakietu |

Instrukcje asystentów ładują niektóre polskie pliki po nazwie, dlatego te pliki są w każdym pakiecie językowym: `1-start/context.pl.md`, `3-templates/research-problem-card.pl.md`, `3-templates/after-triage.pl.md`, `3-templates/cultural-check.pl.md`, `3-templates/tool-disclosure.pl.md` i `4-without-ai/README.pl.md`.

## Gdy coś nie działa

Każdy agent ma w instrukcjach drogi zapasowe. Kolejność: agenci Copilot, potem dowolny asystent AI z plikami pakietu, potem Word i Excel bez AI (`4-without-ai/README.pl.md`).

## Licencje

Treść własna pakietu jest na licencji CC BY-NC-SA 4.0 (Creative Commons Uznanie autorstwa, Użycie niekomercyjne, Na tych samych warunkach). Treść własna ma dwie licencje (dual licence): licencja komercyjna na zapytanie, mentalpingoperator@gmail.com, warunki w [`LICENSE-COMMERCIAL.pl.md`](LICENSE-COMMERCIAL.pl.md). `method/prompts/` i `method/protocols/` pozostają na licencji CC BY-SA 4.0, czcionka w `design/fonts/` na licencji SIL Open Font License 1.1. Zakres według folderów i pełny tekst: `LICENSE`.

Tryby „sprint“ i „przekład na polski“ dojdą po decyzjach autora.

Przed wydaniem: sprawdzenie polskiego tekstu przez autora, test agentów w Copilot, kontrola przed publikacją.
