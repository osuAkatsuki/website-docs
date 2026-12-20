---
title: "Risoluzione dei problemi del patcher"
reference_version: 2c257c8d4d199d982d9d25a02b0fb2fa
---

## Non riesco ad attivare i miss o il fail in Relax quando uso il patcher!
Se non vedi le due opzioni "Akatsuki" in cima al menu delle opzioni, significa che il patcher non è stato davvero caricato nel gioco. Di solito succede perché Windows Defender segnala per errore i file del patcher come dannosi. Dato che possiamo fare ben poco per rimediare, l'unico modo per risolvere il problema è disattivare **temporaneamente** Windows Defender:

- Apri le impostazioni di **Sicurezza di Windows** aprendo il **menu Start** e digitando "Sicurezza di Windows".
- Seleziona **Protezione da virus e minacce**.
- In **Impostazioni di Protezione da virus e minacce**, seleziona **Gestisci impostazioni**.
- Disattiva **Protezione in tempo reale**.
- Scarica di nuovo il patcher dalla [pagina di download ufficiale](https://akatsuki.gg/patcher).

Tieni presente che la protezione in tempo reale si riattiverà automaticamente dopo un po', quindi, per evitare che il problema si ripresenti, ti consigliamo di escludere il file del patcher da Windows Defender:

- Nello stesso menu **Impostazioni di Protezione da virus e minacce**, scorri verso il basso fino a trovare **Esclusioni**.
- Seleziona **Aggiungi o rimuovi esclusioni** (potrebbe essere necessario concedere all'applicazione i privilegi di amministratore).
- Seleziona **Aggiungi un'esclusione** > **File** e scegli il file eseguibile del patcher.
- Potresti dover escludere anche la cartella temporanea, che contiene altri file necessari al patcher:
- Seleziona **Aggiungi un'esclusione** > **Cartella** e digita `%temp%` nella barra degli indirizzi in alto.
- Fai clic su **Selezione cartella**.

## Non riesco a giocare nessuna beatmap quando uso il patcher! ("Beatmap could not be loaded successfully")
Per risolvere questo problema, devi indicare di nuovo la posizione della tua cartella di osu! tramite il patcher:

- Apri il file eseguibile del patcher.
- Fai clic sull'opzione **Locate** (Individua) e vai alla tua cartella di osu!.
- Fai clic su **Selezione cartella**.
- Avvia osu! tramite il patcher.

## Non riesco ad avviare il patcher! (OS Error 10061)
Stai cercando di avviare una vecchia versione del patcher che non è più supportata. Scarica l'ultima versione del patcher dalla [pagina di download ufficiale](https://akatsuki.gg/patcher).

## Ho ancora problemi!
Se hai ancora problemi dopo aver seguito questa guida, apri un ticket sul nostro [Discord](https://akatsuki.gg/discord) e descrivi il problema. Faremo del nostro meglio per aiutarti!
