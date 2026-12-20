---
title: "So verbindest du dich"
reference_version: 97d1b88975a17b794a7e547469227598
---

## So verbindest du dich mit Akatsuki: Patcher

- Lade den Akatsuki Patcher herunter, du findest ihn [hier](https://akatsuki.gg/patcher).
- Starte den Akatsuki Patcher.
- Viel Spaß beim osu!-Spielen auf Akatsuki!

Der Patcher sendet uns technische Informationen, wie in unserer [Datenschutzerklärung](https://akatsuki.gg/doc/privacy) beschrieben.

## So verbindest du dich mit Akatsuki: Windows-Verknüpfung

- Such die Anwendung `osu!.exe` auf deinem Computer.
- Klick mit der rechten Maustaste auf die Datei `osu!.exe` und wähle **Verknüpfung erstellen**.
- Klick mit der rechten Maustaste auf die neu erstellte Verknüpfung und wähle **Eigenschaften**.
- Füge in den **Eigenschaften** im Feld **Ziel** `-devserver akatsuki.gg` hinzu.
- Klick auf **Übernehmen**, um die Änderungen zu speichern.
- Schließ das Fenster **Eigenschaften**.
- Starte das Spiel über die Verknüpfung.
- Viel Spaß beim osu!-Spielen auf Akatsuki!

Ein Video-Tutorial findest du außerdem [hier](https://youtu.be/vN8zqgmN_kI)!

## So verbindest du dich mit Akatsuki: Linux 

- Öffne dein Startskript für osu!.
- Falls `"$@"` noch nicht hinter `osu!.exe` steht, füge es hinzu. Ändere zum Beispiel `wine osu\!.exe` in `wine osu\!.exe "$@"`.
- Häng beim Starten des Skripts `-devserver akatsuki.gg` an. Wenn du osu! normalerweise mit `./osu.sh` startest, führ also `./osu.sh -devserver akatsuki.gg` aus.

Wenn du ausschließlich auf Akatsuki spielst, kannst du `"$@"` durch `-devserver akatsuki.gg` ersetzen. So musst du die Serveradresse nicht jedes Mal eintippen, wenn du spielen willst!

## So verbindest du dich mit Akatsuki: macOS

### Wenn du `osu!.exe` direkt startest: 
- Such in den Dateieigenschaften nach **EXE Flags**.
- Füge im Argumentfeld `-devserver akatsuki.gg` hinzu.
- Speichere die Änderungen und starte das Spiel dann ganz normal.
- Viel Spaß beim osu!-Spielen auf Akatsuki!

### Wenn du `osu!.exe` über eine Batch-Datei (`execute.bat`) startest:
- Öffne die **Batch-Datei** in einem Texteditor.
- Füge `-devserver akatsuki.gg` in derselben Zeile hinzu, in der `C:\osu!\osu!.exe` gestartet wird.
- Speichere die Änderungen und starte die Datei dann ganz normal.
- Viel Spaß beim osu!-Spielen auf Akatsuki!

## So kehrst du zu Bancho zurück:

- Entferne den Befehl `-devserver akatsuki.gg` aus der Verknüpfung, mit der du osu! startest.

Wir empfehlen dir, mindestens zwei Verknüpfungen zu haben: eine für den [offiziellen Server](https://osu.ppy.sh) und eine für Akatsuki. Aus Sicherheitsgründen musst du deine Anmeldedaten bei jedem Serverwechsel neu eingeben.

## Problemlösung:

- Wenn du Probleme hast, kannst du dich jederzeit über unseren [Discord](https://akatsuki.gg/discord) bei uns melden!
