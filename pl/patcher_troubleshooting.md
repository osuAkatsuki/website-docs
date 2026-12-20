---
title: "Rozwiązywanie problemów z patcherem"
reference_version: 2c257c8d4d199d982d9d25a02b0fb2fa
---

## Nie mogę włączyć missów/faili na Relaxie, gdy używam patchera!
Jeśli na górze menu opcji nie widzisz dwóch opcji „Akatsuki”, to znaczy, że patcher tak naprawdę nie został wczytany do gry. Zwykle dzieje się tak dlatego, że Windows Defender błędnie uznaje pliki patchera za złośliwe. Niewiele możemy na to poradzić, więc jedynym sposobem na rozwiązanie tego problemu jest **tymczasowe** wyłączenie Windows Defendera:

- Otwórz ustawienia **Zabezpieczenia Windows**: otwórz **menu Start** i wpisz „Zabezpieczenia Windows”.
- Wybierz **Ochrona przed wirusami i zagrożeniami**.
- W sekcji **Ustawienia ochrony przed wirusami i zagrożeniami** wybierz **Zarządzaj ustawieniami**.
- Wyłącz **Ochronę w czasie rzeczywistym**.
- Pobierz patcher ponownie z [oficjalnej strony pobierania](https://akatsuki.gg/patcher).

Pamiętaj, że ochrona w czasie rzeczywistym po pewnym czasie automatycznie włączy się ponownie. Aby problem nie powrócił, zalecamy dodanie pliku patchera do wykluczeń Windows Defendera:

- W tym samym menu **Ustawienia ochrony przed wirusami i zagrożeniami** przewiń w dół do sekcji **Wykluczenia**.
- Wybierz **Dodaj lub usuń wykluczenia** (może być konieczne przyznanie aplikacji uprawnień administratora).
- Wybierz **Dodaj wykluczenie** > **Plik** i wskaż plik wykonywalny patchera.
- Może być też konieczne wykluczenie folderu tymczasowego, który również zawiera pliki potrzebne patcherowi:
- Wybierz **Dodaj wykluczenie** > **Folder** i wpisz `%temp%` w pasku adresu na górze.
- Kliknij **Wybierz folder**.

## Nie mogę zagrać żadnej beatmapy, gdy używam patchera! („Beatmap could not be loaded successfully”)
Aby rozwiązać ten problem, musisz ponownie wskazać folder osu! w patcherze:

- Otwórz plik wykonywalny patchera.
- Kliknij opcję **Locate** (Zlokalizuj) i przejdź do swojego folderu osu!.
- Kliknij **Wybierz folder**.
- Uruchom osu! za pomocą patchera.

## Nie mogę uruchomić patchera! (OS Error 10061)
Próbujesz uruchomić starą wersję patchera, która nie jest już wspierana. Pobierz najnowszą wersję patchera z [oficjalnej strony pobierania](https://akatsuki.gg/patcher).

## Nadal mam problemy!
Jeśli po wykonaniu kroków z tego poradnika nadal masz problemy, otwórz ticket na naszym [Discordzie](https://akatsuki.gg/discord) i opisz problem. Zrobimy, co w naszej mocy, żeby Ci pomóc!
