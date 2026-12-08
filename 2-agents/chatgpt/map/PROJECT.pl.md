# Projekt „KAIWA: mapa kontekstu”, pola do wklejenia (ChatGPT)

Projekt w ChatGPT (Projects). Wersja robocza, nieprzetestowana w ChatGPT. Konfiguracja: `2-agents/chatgpt/setup.pl.md`.

## Nazwa projektu

KAIWA: mapa kontekstu

## Opis (dla ciebie, ChatGPT go nie wymaga)

Prowadzi mapę kontekstu: tematy z twoich dyktatów i notatek, ich pochodzenie, połączenia między nimi i twoje cele. Proponuje, wpisuje tylko to, co zatwierdzisz, i zapisuje plik Excel z rejestrem skrótów SHA-256. Mapa jest kontekstem, nie zbiorem reguł.

## Instrukcje projektu (Project settings)

Cała zawartość pliku `2-agents/chatgpt/map/INSTRUCTIONS.txt`.

## Pliki projektu (3, jedno wgranie)

1. `1-start/context.pl.md`
2. `3-templates/tool-disclosure.pl.md`
3. `2-agents/chatgpt/map/sprawdz-mape.md` (kod sprawdzenia mapy)

Ta sama lista w `files.txt`.

## Pierwsza wiadomość w nowej rozmowie

```text
start. Obowiązujący plik mapy w tej sesji: <nazwa pliku albo „nowa mapa”>. Dołączam też pliki dyktatów: <nazwy>.
```

## Co dołączasz w rozmowie

Obowiązujący plik mapy (`mapa-….xlsx`) i pliki dyktatów (`dictation-….xlsx`) z bieżącej pracy. Po każdej zmianie pobierasz nowy plik mapy.
