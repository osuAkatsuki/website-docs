---
title: "Comment se connecter"
reference_version: 97d1b88975a17b794a7e547469227598
---

## Comment se connecter à Akatsuki : patcher

- Télécharge le patcher Akatsuki, que tu trouveras [ici](https://akatsuki.gg/patcher).
- Lance le patcher Akatsuki.
- Amuse-toi bien sur osu! avec Akatsuki !

Le patcher nous envoie des informations techniques, comme décrit dans notre [politique de confidentialité](https://akatsuki.gg/doc/privacy).

## Comment se connecter à Akatsuki : raccourci Windows

- Trouve l'application `osu!.exe` sur ton ordinateur.
- Fais un clic droit sur le fichier `osu!.exe` et sélectionne **Créer un raccourci**.
- Fais un clic droit sur le raccourci que tu viens de créer et sélectionne **Propriétés**.
- Dans **Propriétés**, ajoute `-devserver akatsuki.gg` dans le champ **Cible**.
- Clique sur le bouton **Appliquer** pour enregistrer les modifications.
- Ferme la fenêtre **Propriétés**.
- Lance le jeu depuis le raccourci.
- Amuse-toi bien sur osu! avec Akatsuki !

Tu peux aussi trouver un tutoriel vidéo [ici](https://youtu.be/vN8zqgmN_kI) !

## Comment se connecter à Akatsuki : Linux 

- Ouvre ton script de lancement d'osu!.
- Si `"$@"` n'est pas déjà présent après `osu!.exe`, ajoute-le. Par exemple, remplace `wine osu\!.exe` par `wine osu\!.exe "$@"`.
- Quand tu lances le script, ajoute `-devserver akatsuki.gg`. Par exemple, si tu utilises d'habitude `./osu.sh` pour lancer osu!, exécute `./osu.sh -devserver akatsuki.gg`.

Si tu joues exclusivement sur Akatsuki, tu peux remplacer `"$@"` par `-devserver akatsuki.gg`. Comme ça, tu n'auras pas besoin de taper l'adresse du serveur chaque fois que tu veux jouer !

## Comment se connecter à Akatsuki : macOS

### Si tu lances `osu!.exe` directement : 
- Cherche **EXE Flags** dans les propriétés du fichier.
- Ajoute `-devserver akatsuki.gg` dans le champ des arguments.
- Enregistre les modifications, puis lance-le normalement.
- Amuse-toi bien sur osu! avec Akatsuki !

### Si tu lances `osu!.exe` via un fichier bat (`execute.bat`) :
- Ouvre le **fichier bat** dans un éditeur de fichiers.
- Ajoute `-devserver akatsuki.gg` sur la même ligne que start `C:\osu!\osu!.exe`.
- Enregistre les modifications, puis lance-le normalement.
- Amuse-toi bien sur osu! avec Akatsuki !

## Comment revenir sur Bancho :

- Retire la commande `-devserver akatsuki.gg` du raccourci que tu utilises pour lancer osu!.

Il est recommandé de garder au moins deux raccourcis : un pour le [serveur officiel](https://osu.ppy.sh) et un autre pour Akatsuki. Pour des raisons de sécurité, tu devras saisir à nouveau tes identifiants chaque fois que tu changes de serveur.

## Dépannage :

- Si tu as le moindre problème, n'hésite pas à nous contacter sur notre [Discord](https://akatsuki.gg/discord) !
