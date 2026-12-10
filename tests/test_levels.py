"""Les test du chargement des niveaux. Lancer depuis PyxelPush/ : python -m unittest tests.test_levels"""

import unittest

from game.levels import LEVELS, load_level, build_state


class TestLoadLevel(unittest.TestCase):

    def test_level1(self):
        state = load_level(LEVELS[0])
        self.assertEqual(state["player"], (2, 2))
        self.assertEqual(state["boxes"], {(3, 2)})
        self.assertEqual(state["moves"], 0)
        self.assertEqual(state["grid"][2], ["#", " ", " ", " ", ".", " ", "#"])

    def test_all_levels_load(self):
        for path in LEVELS:
            state = load_level(path)
            self.assertIsNotNone(state["player"])

    def test_boxe_and_player_on_target(self):
        state = build_state(["######", "#+*$ #", "######"])
        self.assertEqual(state["player"], (1, 1))
        self.assertIn((2, 1), state["boxes"])
        self.assertEqual(state["grid"][1][1], ".")   
        self.assertEqual(state["grid"][1][2], ".")  

    def test_uneven_lines(self):
        state = build_state(["####", "#@$.#", "#####"])
        width = {len(row) for row in state["grid"]}
        self.assertEqual(width, {5})

    def test_reset_gives_fresh_state(self):
        state = load_level(LEVELS[0])
        state["player"] = (3, 2)
        state["moves"] = 5
        fresh = load_level(LEVELS[0])
        self.assertEqual(fresh["player"], (2, 2))
        self.assertEqual(fresh["moves"], 0)

    def test_errors(self):
        with self.assertRaises(ValueError):
            build_state(["#####", "#@$$.#", "#####"])  
        with self.assertRaises(ValueError):
            build_state(["#####", "# $.#", "#####"])   
        with self.assertRaises(ValueError):
            build_state(["#####", "#@$x.#", "#####"])   


if __name__ == "__main__":
    unittest.main()