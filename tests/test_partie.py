"""Tests de la partie, de la carte café (US-09), de l'export (US-10) et de la reprise (US-11)."""
import json
import tempfile
import unittest
from pathlib import Path

from capi.backlog import Backlog, BacklogInvalide, Fonctionnalite, charger_backlog
from capi.partie import Partie, SaisieInvalide, creer_joueurs
from capi.sauvegarde import exporter, reprendre, sauvegarder


def nouvelle_partie(regle="mediane"):
    backlog = Backlog("Biblio", [Fonctionnalite("F1", "Chercher"), Fonctionnalite("F2", "Emprunter")])
    return Partie(creer_joueurs(["Ana", "Ben"]), backlog, regle)


def faire_voter(partie, *cartes):
    for joueur, carte in zip(partie.joueurs, cartes):
        partie.voter(joueur.pseudo, carte)


class TestVote(unittest.TestCase):

    def test_CA_04_1_double_vote_refuse(self):
        partie = nouvelle_partie()
        partie.voter("Ana", "5")
        with self.assertRaises(SaisieInvalide):
            partie.voter("Ana", "8")

    def test_CA_08_1_passe_a_la_suivante_au_tour_1(self):
        partie = nouvelle_partie()
        faire_voter(partie, "3", "8")
        partie.cloturer_tour()
        faire_voter(partie, "5", "5")
        partie.cloturer_tour()
        self.assertEqual((partie.fonctionnalite_courante.id, partie.tour), ("F2", 1))


class TestFichiers(unittest.TestCase):

    def setUp(self):
        temporaire = tempfile.TemporaryDirectory()
        self.addCleanup(temporaire.cleanup)
        self.dossier = Path(temporaire.name)

    def test_CA_09_1_pause_seulement_si_tous_jouent_cafe(self):
        partie = nouvelle_partie()
        faire_voter(partie, "cafe", "5")
        self.assertFalse(partie.pause_cafe())
        partie.nouveau_tour()
        faire_voter(partie, "cafe", "cafe")
        self.assertTrue(partie.pause_cafe())

    def test_CA_10_1_export_contient_estimations_et_regle(self):
        partie = nouvelle_partie("strict")
        for carte in ("5", "1/2"):
            faire_voter(partie, carte, carte)
            partie.cloturer_tour()
        donnees = json.loads(exporter(partie, self.dossier).read_text(encoding="utf-8"))
        self.assertEqual([f["estimation"] for f in donnees["fonctionnalites"]], ["5", "1/2"])
        self.assertEqual(donnees["regle"], "strict")

    def test_CA_10_2_export_n_ecrase_pas_un_fichier(self):
        partie = nouvelle_partie()
        premier, second = exporter(partie, self.dossier), exporter(partie, self.dossier)
        self.assertNotEqual(premier, second)
        self.assertTrue(premier.exists() and second.exists())

    def test_CA_11_1_reprise_au_meme_endroit(self):
        partie = nouvelle_partie()
        faire_voter(partie, "5", "5")
        partie.cloturer_tour()  # F1 estimée à 5
        faire_voter(partie, "2", "8")
        partie.cloturer_tour()  # F2 : revote, donc tour 2
        faire_voter(partie, "cafe", "cafe")
        reprise = reprendre(sauvegarder(partie, self.dossier))
        self.assertEqual(reprise.backlog.fonctionnalites[0].estimation, "5")
        self.assertEqual((reprise.fonctionnalite_courante.id, reprise.tour), ("F2", 2))
        self.assertEqual(reprise.regle, "mediane")
        self.assertEqual([j.pseudo for j in reprise.joueurs], ["Ana", "Ben"])

    def test_CA_11_2_fichier_qui_n_est_pas_une_sauvegarde(self):
        chemin = self.dossier / "backlog.json"
        chemin.write_text('{"fonctionnalites": [{"id": "F1", "titre": "Chercher"}]}', encoding="utf-8")
        with self.assertRaises(BacklogInvalide):
            reprendre(chemin)

    def test_CA_02_1_backlog_invalide_refuse(self):
        chemin = self.dossier / "mauvais.json"
        for texte in ("pas du json", "[]", '{"fonctionnalites": []}', '{"fonctionnalites": [{"id": "F1"}]}'):
            chemin.write_text(texte, encoding="utf-8")
            with self.subTest(texte=texte), self.assertRaises(BacklogInvalide):
                charger_backlog(chemin)


if __name__ == "__main__":
    unittest.main()
