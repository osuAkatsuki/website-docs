---
title: "Jak się połączyć"
reference_version: 97d1b88975a17b794a7e547469227598
---

## Jak połączyć się z Akatsuki: Patcher

- Pobierz Akatsuki Patcher, znajdziesz go [tutaj](https://akatsuki.gg/patcher).
- Uruchom Akatsuki Patcher.
- Miłej gry w osu! na Akatsuki!

Patcher wysyła nam informacje techniczne, co opisujemy w naszej [polityce prywatności](https://akatsuki.gg/doc/privacy).

## Jak połączyć się z Akatsuki: skrót w Windowsie

- Znajdź na swoim komputerze aplikację `osu!.exe`.
- Kliknij plik `osu!.exe` prawym przyciskiem myszy i wybierz **Utwórz skrót**.
- Kliknij nowo utworzony skrót prawym przyciskiem myszy i wybierz **Właściwości**.
- W oknie **Właściwości** dopisz `-devserver akatsuki.gg` w polu **Element docelowy**.
- Kliknij przycisk **Zastosuj**, aby zapisać zmiany.
- Zamknij okno **Właściwości**.
- Uruchom grę za pomocą skrótu.
- Miłej gry w osu! na Akatsuki!

Poradnik wideo znajdziesz [tutaj](https://youtu.be/vN8zqgmN_kI)!

## Jak połączyć się z Akatsuki: Linux 

- Otwórz swój skrypt uruchamiający osu!.
- Jeśli po `osu!.exe` nie ma jeszcze `"$@"`, dopisz to. Na przykład zmień `wine osu\!.exe` na `wine osu\!.exe "$@"`.
- Przy uruchamianiu skryptu dodaj `-devserver akatsuki.gg`. Jeśli na przykład zwykle uruchamiasz osu! poleceniem `./osu.sh`, wpisz `./osu.sh -devserver akatsuki.gg`.

Jeśli grasz wyłącznie na Akatsuki, możesz zastąpić `"$@"` tekstem `-devserver akatsuki.gg`. Dzięki temu nie musisz wpisywać adresu serwera za każdym razem, gdy chcesz zagrać!

## Jak połączyć się z Akatsuki: macOS

### Jeśli uruchamiasz `osu!.exe` bezpośrednio: 
- Znajdź **EXE Flags** (flagi EXE) we właściwościach pliku.
- Dopisz `-devserver akatsuki.gg` w polu argumentów.
- Zapisz zmiany, a potem uruchom grę tak jak zwykle.
- Miłej gry w osu! na Akatsuki!

### Jeśli uruchamiasz `osu!.exe` przez plik bat (`execute.bat`):
- Otwórz **plik bat** w edytorze plików.
- Dopisz `-devserver akatsuki.gg` w tej samej linii, w której jest start `C:\osu!\osu!.exe`.
- Zapisz zmiany, a potem uruchom plik tak jak zwykle.
- Miłej gry w osu! na Akatsuki!

## Jak wrócić na Bancho:

- Usuń polecenie `-devserver akatsuki.gg` ze skrótu, którym uruchamiasz osu!.

Zalecamy mieć co najmniej dwa skróty: jeden do [oficjalnego serwera](https://osu.ppy.sh), a drugi do Akatsuki. Ze względów bezpieczeństwa przy każdej zmianie serwera trzeba ponownie wpisać dane logowania.

## Rozwiązywanie problemów:

- Jeśli masz jakiś problem, śmiało napisz do nas na naszym [Discordzie](https://akatsuki.gg/discord)!
