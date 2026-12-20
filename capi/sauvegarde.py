"""Fichiers JSON écrits par l'application : export final (US-10), sauvegarde café (US-09), reprise (US-11)."""
import json
from pathlib import Path

from capi.backlog import BacklogInvalide, backlog_depuis, lire_json
from capi.partie import Partie, SaisieInvalide, creer_joueurs


def _contenu_commun(partie: Partie) -> dict:
    return {
        "projet": partie.backlog.projet,
        "regle": partie.regle,
        "joueurs": [j.pseudo for j in partie.joueurs],
        "fonctionnalites": [
            {"id": f.id, "titre": f.titre, "estimation": f.estimation}
            for f in partie.backlog.fonctionnalites
        ],
    }


def _ecrire(donnees: dict, dossier: str | Path, nom: str) -> Path:
    """Écrit nom.json dans le dossier, ou nom-2.json, nom-3.json... : un fichier existant n'est jamais écrasé."""
    dossier = Path(dossier)
    dossier.mkdir(parents=True, exist_ok=True)
    texte = json.dumps(donnees, ensure_ascii=False, indent=2) + "\n"
    numero = 1
    while True:
        chemin = dossier / (f"{nom}.json" if numero == 1 else f"{nom}-{numero}.json")
        try:
            with chemin.open("x", encoding="utf-8") as fichier:  # "x" : refuse si le fichier existe
                fichier.write(texte)
            return chemin
        except FileExistsError:
            numero += 1


def exporter(partie: Partie, dossier: str | Path) -> Path:
    """Export final. Le fichier garde le format d'un backlog : il peut être rechargé."""
    return _ecrire(_contenu_commun(partie), dossier, "export-final")


def sauvegarder(partie: Partie, dossier: str | Path) -> Path:
    """Pause café : comme l'export, avec en plus le numéro du tour en cours."""
    return _ecrire({**_contenu_commun(partie), "tour": partie.tour}, dossier, "sauvegarde-cafe")


def reprendre(chemin: str | Path) -> Partie:
    """Recrée la partie : mêmes joueurs, même règle, même tour, estimations déjà faites gardées."""
    donnees = lire_json(chemin)
    for cle in ("joueurs", "regle", "tour"):
        if cle not in donnees:
            raise BacklogInvalide(f'Ce fichier n\'est pas une sauvegarde : clé "{cle}" manquante.')
    if not isinstance(donnees["joueurs"], list):
        raise BacklogInvalide('"joueurs" doit être une liste.')
    if type(donnees["tour"]) is not int or donnees["tour"] < 1:
        raise BacklogInvalide('"tour" doit être un nombre entier à partir de 1.')
    try:
        joueurs = creer_joueurs([str(p) for p in donnees["joueurs"]])
        return Partie(joueurs, backlog_depuis(donnees), str(donnees["regle"]), donnees["tour"])
    except SaisieInvalide as e:
        raise BacklogInvalide(f"Sauvegarde invalide : {e}") from e
