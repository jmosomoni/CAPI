# ADR-02 : Décisions sur les règles de validation

- **Date** : décision du 22/11/2026 (séance 2 ; arrondi déjà choisi en séance 1), rédigée en séance 4
- **Statut** : acceptée
- **Auteurs** : Jason Mosomoni, Victor Charreyron
- **Liens** : US-05, US-06, US-07 ; CA-07.1, CA-07.3, CA-07.4 ; lignes 6, 7 et 8 de la table de décision (`rendus/R2.md`) ; PR #1

## Contexte

Le sujet ne dit pas quoi faire dans certains cas. J'ai dû choisir avant d'écrire les tests et le code.

## Options envisagées

1. **Arrondi** (2, 3, 5, 8 donne 4, mais la carte 4 n'existe pas) : prendre la carte en dessous / prendre la carte au-dessus / revoter.
2. **Égalité** (3, 3, 8, 8) : prendre 3 / prendre 8 / revoter.
3. **Carte « ? », ou « café » jouée par une partie des joueurs** : ne pas la compter / revoter.

## Décision

1. **Arrondi** : la carte au-dessus, donc 5. Je préfère prévoir trop que pas assez.
2. **Égalité** : je fais le même calcul. Le milieu est 5,5, donc on prend 8.
3. **« ? » et « café »** : on revote. Au début (R1), je ne voulais pas les compter. J'ai changé d'avis en R2 : si un joueur ne sait pas, il doit pouvoir poser ses questions.

## Conséquences

- Positives : on sait toujours ce que l'application va répondre, et j'ai un test pour chaque ligne citée.
- **Négatives** (ce que l'on accepte de perdre) : 1. les estimations sont un peu trop hautes ; 2. on garde 8 alors que la moitié des joueurs a voté 3 ; 3. un joueur qui met toujours « ? » bloque la partie.
- Ce qui nous ferait revenir sur cette décision : si des parties restent bloquées à cause du « ? ». On pourrait ne plus le compter à partir du 3e tour.
