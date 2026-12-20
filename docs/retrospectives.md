# Rétrospective

> Usage de l'IA : rédigé avec l'aide de l'IA (Claude), avec l'autorisation de l'enseignant. Voir AI_LOG.md.

## Partie B : rétrospective de fin de projet (séance 4, 3 questions)

### 1. Estimation et réalité (3 US)

| US | Estimation (points) | Temps réel passé | Commentaire |
|---|---|---|---|
| US-05 : premier tour à l'unanimité | 3 | Non noté (voir dessous) | Plus facile que prévu : j'ai réutilisé le code de US-06. |
| US-06 : règle stricte | 2 | Non noté (voir dessous) | Simple : on regarde si toutes les cartes sont pareilles. |
| US-07 : règle médiane | 5 | Non noté (voir dessous) | La plus dure : il faut trouver le milieu, puis la bonne carte. |

Je n'ai pas noté mon temps US par US, et j'ai fait les trois ensemble. Le seul temps que je peux prouver vient des commits du 22/11 : 26 minutes entre les tests (`d5f6bbb`, 19 h 59) et le code des règles (`bbc76e2`, 20 h 25), pour 10 points. La CI a été ajoutée pendant ce temps. L'écriture de la table de décision et des tests n'est pas comptée. La prochaine fois, je noterai le temps de chaque US.

Conclusion sur l'estimation en difficulté (2 lignes) : les points aident à voir quelle US est plus dure qu'une autre, mais ils ne donnent pas un temps. Pour US-05, j'ai mis trop de points, et comme j'ai voté seul, personne ne me l'a fait remarquer.

### 2. Une pratique

Parmi la programmation par paires, les tests écrits avant le code, l'intégration continue et la revue croisée : **laquelle vous a été la plus utile, laquelle vous a le plus gênés ?** Pourquoi, avec un exemple précis de votre projet (3 lignes) :

La plus utile : les tests avant le code. Avant de coder, j'ai dû choisir quoi faire quand la médiane donne 4, car cette carte n'existe pas (CA-07.1). La plus gênante : la revue croisée. Je suis seul, donc j'ai relu ma propre PR #1, et on voit moins bien ses propres erreurs.

### 3. L'IA

- Tâches où elle a fait gagner du temps, et tâches où elle en a fait perdre (d'après `AI_LOG.md`) : j'ai gagné du temps sur la saisie des joueurs, la lecture du JSON, la CI et les règles. J'en ai perdu à relire du code que je n'avais pas écrit et à corriger le vote en double (US-04).
- Nombre de propositions rejetées ou corrigées : 3 corrigées sur 6 (US-01, US-04, CI), 0 rejetée en entier.
- Ce que nous ferions différemment : tester plus vite les cas bizarres. Dans US-04, un joueur pouvait voter deux fois, et son deuxième vote remplaçait le premier sans rien dire.
