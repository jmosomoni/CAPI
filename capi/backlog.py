"""Chargement du backlog JSON (US-02). Aucune entrée/sortie console ici."""
import json
from dataclasses import dataclass, field
from pathlib import Path

from capi.regles import VALEURS


class BacklogInvalide(Exception):
    """Le fichier n'existe pas ou ne respecte pas le format attendu."""


@dataclass
class Fonctionnalite:
    id: str
    titre: str
    estimation: str | None = None  # remplie après le vote


@dataclass
class Backlog:
    projet: str
    fonctionnalites: list[Fonctionnalite] = field(default_factory=list)


def lire_json(chemin: str | Path) -> dict:
    """Lit un fichier JSON qui contient un objet ; BacklogInvalide si ce n'est pas possible."""
    chemin = Path(chemin)
    try:
        donnees = json.loads(chemin.read_text(encoding="utf-8"))
    except FileNotFoundError as e:
        raise BacklogInvalide(f"Fichier introuvable : {chemin}") from e
    except json.JSONDecodeError as e:
        raise BacklogInvalide(f"JSON invalide ({e.msg}, ligne {e.lineno})") from e
    except (OSError, UnicodeDecodeError) as e:
        raise BacklogInvalide(f"Fichier illisible : {chemin}") from e
    if not isinstance(donnees, dict):
        raise BacklogInvalide("Le fichier doit contenir un objet JSON { ... }.")
    return donnees


def backlog_depuis(donnees: dict) -> Backlog:
    """Construit le backlog à partir de {"projet", "fonctionnalites": [{"id", "titre", "estimation"}]}."""
    if "fonctionnalites" not in donnees:
        raise BacklogInvalide('Clé "fonctionnalites" manquante.')
    if not isinstance(donnees["fonctionnalites"], list):
        raise BacklogInvalide('"fonctionnalites" doit être une liste.')
    if not donnees["fonctionnalites"]:
        raise BacklogInvalide("Le backlog ne contient aucune fonctionnalité.")

    fonctionnalites = []
    for i, f in enumerate(donnees["fonctionnalites"], start=1):
        if not isinstance(f, dict) or "id" not in f or "titre" not in f:
            raise BacklogInvalide(f'Fonctionnalité n°{i} : "id" et "titre" sont obligatoires.')
        estimation = f.get("estimation")
        if estimation is not None:
            estimation = str(estimation)
            if estimation not in VALEURS:
                raise BacklogInvalide(f"Fonctionnalité n°{i} : estimation inconnue ({estimation}).")
        fonctionnalites.append(Fonctionnalite(str(f["id"]), str(f["titre"]), estimation))
    return Backlog(str(donnees.get("projet", "Projet sans nom")), fonctionnalites)


def charger_backlog(chemin: str | Path) -> Backlog:
    return backlog_depuis(lire_json(chemin))
