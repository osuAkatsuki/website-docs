---
title: "Dépannage du patcher"
reference_version: 2c257c8d4d199d982d9d25a02b0fb2fa
---

## Je n'arrive pas à activer les miss ou le fail en Relax avec le patcher !
Si tu ne vois pas les deux options « Akatsuki » en haut du menu des options, c'est que le patcher n'a en fait pas été chargé dans le jeu. En général, c'est parce que Windows Defender considère à tort les fichiers du patcher comme malveillants. Comme nous ne pouvons pas y faire grand-chose, la seule façon de régler ce problème est de désactiver **temporairement** Windows Defender :

- Ouvre les paramètres de **Sécurité Windows** en ouvrant le **menu Démarrer** et en tapant « Sécurité Windows ».
- Sélectionne **Protection contre les virus et menaces**.
- Sous **Paramètres de protection contre les virus et menaces**, sélectionne **Gérer les paramètres**.
- Désactive la **Protection en temps réel**.
- Retélécharge le patcher depuis la [page de téléchargement officielle](https://akatsuki.gg/patcher).

Attention, la protection en temps réel se réactive automatiquement au bout d'un certain temps. Pour éviter que le problème ne revienne, il est donc recommandé d'exclure le fichier du patcher de Windows Defender :

- Dans le même menu **Paramètres de protection contre les virus et menaces**, fais défiler jusqu'à **Exclusions**.
- Sélectionne **Ajouter ou supprimer des exclusions** (tu devras peut-être accorder les droits d'administrateur à l'application).
- Sélectionne **Ajouter une exclusion** > **Fichier**, puis choisis le fichier exécutable du patcher.
- Tu devras peut-être aussi exclure le dossier temporaire, qui contient également des fichiers nécessaires au patcher :
- Sélectionne **Ajouter une exclusion** > **Dossier**, puis tape `%temp%` dans la barre d'adresse en haut.
- Clique sur **Sélectionner un dossier**.

## Je ne peux jouer aucune beatmap avec le patcher ! (« Beatmap could not be loaded successfully »)
Pour régler ce problème, tu dois indiquer à nouveau l'emplacement de ton dossier osu! dans le patcher :

- Ouvre le fichier exécutable du patcher.
- Clique sur l'option **Locate** (localiser), puis va jusqu'à ton dossier osu!.
- Clique sur **Sélectionner un dossier**.
- Lance osu! avec le patcher.

## Je n'arrive pas à lancer le patcher ! (OS Error 10061)
Tu essaies de lancer une ancienne version du patcher qui n'est plus prise en charge. Télécharge la dernière version depuis la [page de téléchargement officielle](https://akatsuki.gg/patcher).

## J'ai toujours des problèmes !
Si tu as toujours des problèmes après avoir suivi ce guide, ouvre un ticket sur notre [Discord](https://akatsuki.gg/discord) et décris le problème. Nous ferons de notre mieux pour t'aider !
