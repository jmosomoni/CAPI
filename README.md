# CAPI : planning poker

[![CI](https://github.com/jmosomoni/CAPI/actions/workflows/ci.yml/badge.svg)](https://github.com/jmosomoni/CAPI/actions/workflows/ci.yml)

Application de planning poker dans le terminal, pour 2 à 10 joueurs sur le même ordinateur.
Elle charge un backlog JSON, fait voter les joueurs en secret, puis applique la règle choisie.
À la fin, elle écrit le backlog estimé dans un fichier JSON.

## Installation

Il faut Git et Python 3.10 ou plus (la CI utilise Python 3.12). Il n'y a rien d'autre à installer.

```bash
git clone https://github.com/jmosomoni/CAPI.git
cd CAPI
```

## Lancer l'application

```bash
python3 main.py
```

Avec un backlog choisi, ou pour reprendre une partie sauvegardée :

```bash
python3 main.py exemples/backlog-bibliotheque.json
python3 main.py --reprendre exemples/sauvegarde-cafe.json
```

Sous Windows, remplacer `python3` par `py`.

## Lancer les tests

```bash
python3 -m unittest discover -s tests -t . -v
```

## Règles de vote

La règle se choisit au lancement : taper `strict` ou `mediane`.

- **Premier tour** : il faut toujours l'unanimité, quelle que soit la règle.
- **strict** : l'unanimité est demandée à chaque tour.
- **mediane** : à partir du 2e tour, on garde la médiane des votes. Si elle ne tombe pas sur une carte, on prend la carte au-dessus.

Cartes : `0 1/2 1 2 3 5 8 13 20 40 100 ? cafe`

- `?` : on revote.
- `cafe` : si **tous** les joueurs la jouent, la partie est sauvegardée et l'application s'arrête. Sinon, on revote.

## Fichiers JSON

Les fichiers créés par l'application vont dans le dossier `parties/`. Un fichier existant n'est jamais écrasé.

| Fichier | Contenu | Exemple |
|---|---|---|
| Backlog | `projet` (facultatif) et `fonctionnalites` : une liste avec `id`, `titre` et `estimation` (facultatif) | [backlog-bibliotheque.json](exemples/backlog-bibliotheque.json) |
| Export final | le backlog avec les estimations, plus `regle` et `joueurs` | [export-final.json](exemples/export-final.json) |
| Sauvegarde café | comme l'export, plus `tour` ; `estimation` vaut `null` si ce n'est pas encore estimé | [sauvegarde-cafe.json](exemples/sauvegarde-cafe.json) |

Une fonctionnalité qui a déjà une estimation n'est pas rejouée.

## Documentation du code

Elle est générée par la CI à chaque push. Dans l'onglet [Actions](https://github.com/jmosomoni/CAPI/actions), ouvrir le dernier run et télécharger l'artefact `documentation`.

## Organisation du code

```
main.py                  point d'entrée
src/capi/backlog.py      lit et vérifie le backlog
src/capi/partie.py       joueurs, votes et tours
src/capi/regles.py       règles de vote
src/capi/sauvegarde.py   export, sauvegarde et reprise
src/capi/console.py      affichage et saisie (le seul fichier avec input et print)
```
