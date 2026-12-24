KAIWA SUITE 26.01, wersja 0.2.3 (robocza)

[English](https://github.com/mentalpinG-Ops/KAIWA-SUITE/blob/main/release/release-notes.md) · [Deutsch](https://github.com/mentalpinG-Ops/KAIWA-SUITE/blob/main/release/release-notes.de.md)

To wersja robocza, nie przeszła zewnętrznego sprawdzenia, a większość modułów nie była testowana w wymienionych asystentach.

## Pobierz

Każdy pakiet jest w trzech językach: `en` angielski, `pl` polski, `de` niemiecki. Dla każdego dostawcy [strona pakietu](https://mentalping-ops.github.io/KAIWA-SUITE/index.pl.html) udostępnia jeden pakiet: `copilot`, `gemini-skill`, `chatgpt-plugin`, `claude`, a do pracy bez AI `any`. Pozostałe pakiety są tylko tutaj, w wydaniu.

Skill Gemini i wtyczkę ChatGPT wgraj takie, jakie są. Pozostałe pliki ZIP dla dostawców rozpakuj do folderu i postępuj według `1-start/setup.pl.md` (Copilot) albo `2-agents/<dostawca>/setup.pl.md`. Bez AI zacznij od `4-without-ai/README.pl.md`.

| Plik | Dla |
|---|---|
| `KAIWA-SUITE-copilot-<en\|pl\|de>-<wersja>.zip` | Microsoft 365 Copilot, Agent Builder (nazwę, opis i instrukcje kopiujesz z plików) |
| `KAIWA-SUITE-gemini-skill-<en\|pl\|de>-<wersja>.zip` | Skill Gemini do wgrania (Skills, Create, Upload), `SKILL.md` w głównym folderze, pliki `.md` i `.txt` oraz jedna ikona (`kaiwa-icon-192.png`), bez skryptów |
| `KAIWA-SUITE-chatgpt-plugin-<en\|pl\|de>-<wersja>.zip` | Wtyczka ChatGPT z czterema skillami w każdym czacie konta (Plugins, przycisk dodawania, przesłanie archiwum wtyczki) |
| `KAIWA-SUITE-claude-<en\|pl\|de>-<wersja>.zip` | Claude (projekty w claude.ai, skille w Claude Code) |
| `KAIWA-SUITE-any-<en\|pl\|de>-<wersja>.zip` | Bez dostawcy: szablony, protokoły, skrypty, Word i Excel |
| `KAIWA-SUITE-copilot-skill-<en\|pl\|de>-<wersja>.zip` | Copilot: „Plug-Ins” > „Add” > „Upload”, jeden `SKILL.md` w głównym folderze |
| `KAIWA-SUITE-copilot-plugin-<en\|pl\|de>-<wersja>.zip` | Pakiet wtyczki Copilot (Cowork, Admin Center). Niesprawdzony. Wymaga licencji albo administratora. Na uczelnianym koncie Copilot Chat okno „Upload” przyjmuje tylko skille i odrzuca ten ZIP. |
| `KAIWA-SUITE-gemini-<en\|pl\|de>-<wersja>.zip` | Google Gemini, pliki dla wszystkich dróg z instrukcją |
| `KAIWA-SUITE-chatgpt-<en\|pl\|de>-<wersja>.zip` | ChatGPT (konto Go, projekty) |
| `KAIWA-SUITE-chatgpt-project-kit-<en\|pl\|de>-<wersja>.zip` | Zestaw projektowy ChatGPT do każdego projektu tematycznego: instrukcje projektu, rejestry, szablon Word, opis |
| `SHA256SUMS.txt`, `release-manifest.json` | Sumy kontrolne i lista plików |

Te same pliki bez wersji w nazwie to stałe linki.

## Stan testów

**ChatGPT (wtyczka).** Wypróbowano (listopad 2026, konto ChatGPT Go): instalację wtyczki i znalezienie jej w menu plusa z ikoną oraz analizę we wcześniejszej wersji. W tych przebiegach analiza nie trzymała się wszystkich zasad: brakowało obrazu menu, pominięto krok, kontekst nie został przejęty dosłownie, ramę zastosowano bez jej pełnego tekstu. Instrukcje potem poprawiono i nie uruchomiono ich ponownie. Nie próbowano: strumienia świadomości, mapy kontekstu, źródeł, zestawu projektowego, czterech projektów. Uwaga: sprawdź każdy plik i każdy skrót, który tworzy ChatGPT.

**Gemini (skill ZIP).** Wypróbowano (listopad 2026): przesłanie, aktywację i analizę ze skillem o tej samej budowie oraz start sesji strumienia we wcześniejszej wersji. Nie próbowano: zakończenia sesji strumienia, mapy kontekstu, źródeł, drogi przez Gem. Uwaga: Gemini podał, że w czacie ze skillem nie może uruchamiać kodu (to wypowiedź modelu). Wtedy nie ma skrótów ani pliku Excel. Nie polegaj na zapewnieniu, że coś zostało zapisane.

**Copilot (pakiet, Agent Builder).** Wypróbowano (październik i listopad 2026, konto uczelniane): tworzenie agenta i pierwszy test agenta strumienia bez protokołu. Nie próbowano: mapy kontekstu, analizy i źródeł w tej postaci. Uwaga: dla mapy kontekstu wiarygodne jest tylko sprawdzenie na własnym komputerze, a pliki Excel noszą imię i nazwisko właściciela konta.

**Claude (pakiet).** Nie wypróbowano w Claude.

## Uwaga

- Nie przeciągaj ZIP do czatu Copilot, nie jest przyjmowany jako załącznik (w niemieckim interfejsie komunikat „Format wird nicht unterstützt”). Najpierw rozpakuj.
- Pliki Excel z Copilot mają we właściwościach imię i nazwisko właściciela konta. Sprawdź to, zanim je komuś przekażesz.
- Skrót w rejestrze pokazuje, że tekst nie zmienił się po zapisie, nie że przepisano go wiernie.

## Licencja

Treść własna na CC BY-NC-SA 4.0, kopie w `method/` na CC BY-SA 4.0, czcionka na licencji OFL. Użycie komercyjne wymaga osobnej licencji, zob. `LICENSE-COMMERCIAL.pl.md`. Udział AI jest wymieniony w `DISCLOSURE.pl.md`. Uwagi są mile widziane: który asystent, co działało, a co nie. Napisz na adres **mentalpingoperator@gmail.com** z tematem „KAIWA feedback”.
