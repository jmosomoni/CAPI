"""Interface console. Elle appelle la logique de capi.partie / capi.backlog / capi.regles / capi.sauvegarde, sans en contenir."""
import getpass
import sys

from capi.backlog import BacklogInvalide, charger_backlog
from capi.partie import CARTES, Partie, SaisieInvalide, creer_joueurs, valider_nb_joueurs
from capi.regles import REGLES
from capi.sauvegarde import exporter, reprendre, sauvegarder

CHEMIN_PAR_DEFAUT = "exemples/backlog-bibliotheque.json"
DOSSIER_PARTIES = "parties"  # exports et sauvegardes


def demander_nb_joueurs() -> int:
    while True:
        try:
            return valider_nb_joueurs(int(input("Nombre de joueurs (2 à 10) : ")))
        except ValueError:
            print("  -> Entrez un nombre entier.")
        except SaisieInvalide as e:
            print(f"  -> {e}")


def demander_joueurs():
    nb = demander_nb_joueurs()
    while True:
        pseudos = [input(f"Pseudo du joueur {i} : ") for i in range(1, nb + 1)]
        try:
            return creer_joueurs(pseudos)
        except SaisieInvalide as e:
            print(f"  -> {e} Recommençons la saisie des pseudos.")


def demander_regle() -> str:
    choix = " / ".join(REGLES)
    while True:
        regle = input(f"Règle de validation à partir du 2e tour ({choix}) : ").strip().lower()
        if regle in REGLES:
            return regle
        print(f"  -> Règle inconnue. Choisissez parmi : {choix}.")


def demander_backlog(chemin_argument: str | None):
    chemin = chemin_argument
    while True:
        if chemin is None:
            chemin = input(f"Fichier backlog JSON [{CHEMIN_PAR_DEFAUT}] : ").strip() or CHEMIN_PAR_DEFAUT
        try:
            return charger_backlog(chemin)
        except BacklogInvalide as e:
            print(f"  -> {e}")
            chemin = None


def tour_de_vote(partie: Partie) -> None:
    print(f"\nCartes : {' '.join(CARTES)}")
    print("Chaque joueur tape sa carte en secret, puis passe le clavier au suivant.")
    for joueur in partie.joueurs:
        while True:
            # getpass masque la saisie : les autres joueurs ne voient pas la carte
            carte = getpass.getpass(f"{joueur.pseudo}, votre carte (saisie masquée) : ").strip()
            try:
                partie.voter(joueur.pseudo, carte)
                break
            except SaisieInvalide as e:
                print(f"  -> {e}")
    print("\nTous les joueurs ont voté. Révélation :")
    for pseudo, carte in partie.reveler().items():
        print(f"  {pseudo:<15} {carte}")


def demander_reprise() -> bool:
    while True:
        choix = input("Nouvelle partie (n) ou reprendre une sauvegarde (r) ? [n] : ").strip().lower()
        if choix in ("", "n", "r"):
            return choix == "r"
        print("  -> Répondez n ou r.")


def demander_sauvegarde(chemin: str | None) -> Partie:
    while True:
        if chemin is None:
            chemin = input("Fichier de sauvegarde JSON : ").strip()
        try:
            return reprendre(chemin)
        except BacklogInvalide as e:
            print(f"  -> {e}")
            chemin = None


def ecrire_fichier(ecrire, partie: Partie):
    """Écrit l'export ou la sauvegarde ; si le dossier ne marche pas, en demande un autre."""
    dossier = DOSSIER_PARTIES
    while True:
        try:
            return ecrire(partie, dossier)
        except OSError as e:
            print(f"  -> Écriture impossible dans {dossier} ({e.strerror}).")
            dossier = input("Autre dossier : ").strip() or DOSSIER_PARTIES


def preparer_partie(argv: list[str]) -> Partie:
    if argv and argv[0] == "--reprendre":
        return demander_sauvegarde(argv[1] if len(argv) > 1 else None)
    if not argv and demander_reprise():
        return demander_sauvegarde(None)
    joueurs = demander_joueurs()
    regle = demander_regle()
    return Partie(joueurs, demander_backlog(argv[0] if argv else None), regle)


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    print("=== CAPI : planning poker ===\n")
    partie = preparer_partie(argv)
    fonctionnalites = partie.backlog.fonctionnalites

    print(f"\nProjet : {partie.backlog.projet} ({len(fonctionnalites)} fonctionnalités)")
    print(f"Joueurs : {', '.join(j.pseudo for j in partie.joueurs)} ; règle : {partie.regle}")
    deja = sum(f.estimation is not None for f in fonctionnalites)
    if deja:
        print(f"Déjà estimées : {deja}")

    while not partie.est_terminee():
        f = partie.fonctionnalite_courante
        print(f"\n--- [{f.id}] {f.titre} : tour {partie.tour} ---")
        if partie.tour == 1:
            print("(Premier tour : il faut l'unanimité.)")
        tour_de_vote(partie)
        if partie.pause_cafe():
            chemin = ecrire_fichier(sauvegarder, partie)
            print(f"\n=> Pause café ! Partie sauvegardée dans {chemin}")
            print(f"Pour la reprendre : python3 main.py --reprendre {chemin}")
            return 0
        resultat = partie.cloturer_tour()
        if resultat.valide:
            print(f"\n=> Validé : {f.id} estimée à {resultat.valeur}.")
        else:
            print("\n=> Pas d'accord : les joueurs aux votes extrêmes s'expliquent, puis on revote.")

    print("\n=== Toutes les fonctionnalités sont estimées ===")
    for f in fonctionnalites:
        print(f"  [{f.id}] {f.titre} : {f.estimation}")
    print(f"\nBacklog estimé exporté dans {ecrire_fichier(exporter, partie)}")
    return 0
