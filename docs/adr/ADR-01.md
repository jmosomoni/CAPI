# ADR-01 : Choix du langage et de l'organisation du code


- **Date** : décision du 08/11/2026 (séance 1), rédigée en séance 4
- **Statut** : acceptée
- **Auteurs** : Jason Mosomoni, Victor Charreyron
- **Liens** : US-01, US-02, US-04 ; `capi/`, `main.py` ; PR #1

## Contexte

Je suis seul sur le projet et j'ai 4 séances de 2 h. Il me faut un langage rapide à écrire, et je veux pouvoir tester les règles de vote sans jouer toute une partie.

## Options envisagées

1. **Python, en plusieurs fichiers** : rapide à écrire, rien à installer / certaines erreurs se voient seulement quand on lance le programme.
2. **Python, dans un seul fichier** : encore plus rapide au début / difficile à tester, car tout est mélangé.
3. **Java** : signale plus d'erreurs avant de lancer / plus long à écrire et à mettre en place.

## Décision

Option 1. `console.py` s'occupe de ce qu'on voit à l'écran et de ce qu'on tape. Les autres fichiers s'occupent du backlog, de la partie, des règles et des sauvegardes.

## Conséquences

- Positives : je peux tester les règles directement, et la CI n'a rien à installer.
- **Négatives** (ce que l'on accepte de perdre) : certaines erreurs arrivent tard. La liste des cartes est écrite à deux endroits, donc pour ajouter une carte il faut modifier les deux.
- Ce qui nous ferait revenir sur cette décision : si les joueurs devaient jouer à distance, il faudrait un site web. Je pourrais garder les règles et changer seulement l'affichage.
