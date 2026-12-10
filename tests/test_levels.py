"""Les test du chargement des niveaux. Lancer depuis PyxelPush/ : python -m unittest tests.test_levels"""

import unittest

from game.levels import LEVELS, charger_niveau, construire_state


class TestChargerNiveau(unittest.TestCase):

    def test_niveau1(self):
        state = charger_niveau(LEVELS[0])
        self.assertEqual(state["player"], (2, 2))
        self.assertEqual(state["boxes"], {(3, 2)})
        self.assertEqual(state["moves"], 0)
        self.assertEqual(state["grid"][2], ["#", " ", " ", " ", ".", " ", "#"])

    def test_tous_les_niveaux_se_chargent(self):
        for chemin in LEVELS:
            state = charger_niveau(chemin)
            self.assertIsNotNone(state["player"])

    def test_caisse_et_joueur_sur_cible(self):
        state = construire_state(["######", "#+*$ #", "######"])
        self.assertEqual(state["player"], (1, 1))
        self.assertIn((2, 1), state["boxes"])
        self.assertEqual(state["grid"][1][1], ".")   # la cible reste sous le joueur
        self.assertEqual(state["grid"][1][2], ".")   # la cible reste sous la caisse

    def test_lignes_inegales(self):
        state = construire_state(["####", "#@$.#", "#####"])
        largeurs = {len(rangee) for rangee in state["grid"]}
        self.assertEqual(largeurs, {5})

    def test_reset_donne_un_state_neuf(self):
        state = charger_niveau(LEVELS[0])
        state["player"] = (3, 2)
        state["moves"] = 5
        neuf = charger_niveau(LEVELS[0])
        self.assertEqual(neuf["player"], (2, 2))
        self.assertEqual(neuf["moves"], 0)

    def test_erreurs(self):
        with self.assertRaises(ValueError):
            construire_state(["#####", "#@$$.#", "#####"])   # 2 caisses, 1 cible
        with self.assertRaises(ValueError):
            construire_state(["#####", "# $.#", "#####"])    # pas de joueurs
        with self.assertRaises(ValueError):
            construire_state(["#####", "#@$x.#", "#####"])   # caractère inconnu


if __name__ == "__main__":
    unittest.main()