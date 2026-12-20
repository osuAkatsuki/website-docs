---
title: "Problemlösung für den Patcher"
reference_version: 2c257c8d4d199d982d9d25a02b0fb2fa
---

## Ich kann Relax-Misses/Failen mit Relax nicht aktivieren, wenn ich den Patcher benutze!
Wenn du die beiden „Akatsuki“-Optionen ganz oben im Optionsmenü nicht siehst, wurde der Patcher gar nicht ins Spiel geladen. Das liegt meistens daran, dass Windows Defender die Dateien des Patchers fälschlicherweise als schädlich einstuft. Da wir dagegen kaum etwas tun können, lässt sich das Problem nur beheben, indem du Windows Defender **vorübergehend** deaktivierst:

- Öffne die Einstellungen der **Windows-Sicherheit**, indem du das **Startmenü** öffnest und „Windows-Sicherheit“ eintippst.
- Wähle **Viren- & Bedrohungsschutz** aus.
- Wähle unter **Einstellungen für Viren- & Bedrohungsschutz** die Option **Einstellungen verwalten** aus.
- Deaktiviere den **Echtzeitschutz**.
- Lade den Patcher noch einmal von der [offiziellen Downloadseite](https://akatsuki.gg/patcher) herunter.

Beachte, dass der Echtzeitschutz nach einiger Zeit automatisch wieder aktiviert wird. Damit das Problem nicht erneut auftritt, empfehlen wir dir, die Datei des Patchers von Windows Defender auszuschließen:

- Scroll im selben Menü **Einstellungen für Viren- & Bedrohungsschutz** nach unten, bis du **Ausschlüsse** siehst.
- Wähle **Ausschlüsse hinzufügen oder entfernen** aus (eventuell musst du der Anwendung Administratorrechte gewähren).
- Wähle **Ausschluss hinzufügen** > **Datei** und dann die ausführbare Datei des Patchers aus.
- Eventuell musst du auch den Temp-Ordner ausschließen, der ebenfalls Dateien enthält, die der Patcher braucht:
- Wähle **Ausschluss hinzufügen** > **Ordner** aus und gib oben in die Adressleiste `%temp%` ein.
- Klick auf **Ordner auswählen**.

## Ich kann keine Beatmaps spielen, wenn ich den Patcher benutze! („Beatmap could not be loaded successfully“)
Um dieses Problem zu beheben, musst du deinen osu!-Ordner im Patcher neu festlegen:

- Öffne die ausführbare Datei des Patchers.
- Klick auf die Option **Locate** (Suchen) und navigiere zu deinem osu!-Ordner.
- Klick auf **Ordner auswählen**.
- Starte osu! über den Patcher.

## Ich kann den Patcher nicht starten! (OS Error 10061)
Du versuchst, eine alte Version des Patchers zu starten, die nicht mehr unterstützt wird. Bitte lade die neueste Version des Patchers von der [offiziellen Downloadseite](https://akatsuki.gg/patcher) herunter.

## Ich habe immer noch Probleme!
Wenn du nach dieser Anleitung immer noch Probleme hast, öffne bitte ein Ticket auf unserem [Discord](https://akatsuki.gg/discord) und beschreib das Problem. Wir helfen dir, so gut wir können!
