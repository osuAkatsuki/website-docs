---
title: "Come connettersi"
reference_version: 97d1b88975a17b794a7e547469227598
---

## Come connettersi ad Akatsuki: patcher

- Scarica l'Akatsuki Patcher, lo trovi [qui](https://akatsuki.gg/patcher).
- Avvia l'Akatsuki Patcher.
- Divertiti a giocare a osu! su Akatsuki!

Il patcher ci invia informazioni tecniche, come descritto nella nostra [informativa sulla privacy](https://akatsuki.gg/doc/privacy).

## Come connettersi ad Akatsuki: collegamento di Windows

- Trova l'applicazione `osu!.exe` sul tuo computer.
- Fai clic con il tasto destro sul file `osu!.exe` e seleziona **Crea collegamento**.
- Fai clic con il tasto destro sul collegamento appena creato e seleziona **Proprietà**.
- In **Proprietà**, aggiungi `-devserver akatsuki.gg` nel campo **Destinazione**.
- Fai clic sul pulsante **Applica** per salvare le modifiche.
- Chiudi la finestra **Proprietà**.
- Avvia il gioco dal collegamento.
- Divertiti a giocare a osu! su Akatsuki!

Trovi anche un video tutorial [qui](https://youtu.be/vN8zqgmN_kI)!

## Come connettersi ad Akatsuki: Linux 

- Apri lo script con cui avvii osu!.
- Se dopo `osu!.exe` non c'è già `"$@"`, aggiungilo. Per esempio, modifica `wine osu\!.exe` in `wine osu\!.exe "$@"`.
- Quando avvii lo script, aggiungi `-devserver akatsuki.gg`. Per esempio, se di solito avvii osu! con `./osu.sh`, esegui `./osu.sh -devserver akatsuki.gg`.

Se giochi solo su Akatsuki, puoi sostituire `"$@"` con `-devserver akatsuki.gg`. Così non dovrai scrivere l'indirizzo del server ogni volta che vuoi giocare!

## Come connettersi ad Akatsuki: macOS

### Se avvii `osu!.exe` direttamente: 
- Cerca **EXE Flags** nelle proprietà del file.
- Aggiungi `-devserver akatsuki.gg` nella casella degli argomenti.
- Salva le modifiche, poi avvialo normalmente.
- Divertiti a giocare a osu! su Akatsuki!

### Se avvii `osu!.exe` tramite un file bat (`execute.bat`):
- Apri il **file bat** con un editor di testo.
- Aggiungi `-devserver akatsuki.gg` sulla stessa riga di start `C:\osu!\osu!.exe`.
- Salva le modifiche, poi avvialo normalmente.
- Divertiti a giocare a osu! su Akatsuki!

## Come tornare su Bancho:

- Rimuovi il comando `-devserver akatsuki.gg` dal collegamento che usi per avviare osu!.

Ti consigliamo di tenere almeno due collegamenti: uno per il [server ufficiale](https://osu.ppy.sh) e un altro per Akatsuki. Per motivi di sicurezza, ogni volta che cambi server dovrai inserire di nuovo le tue credenziali di accesso.

## Risoluzione dei problemi:

- Se hai qualche problema, contattaci pure sul nostro [Discord](https://akatsuki.gg/discord)!
