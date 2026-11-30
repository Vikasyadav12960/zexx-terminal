import unittest

from apps.tools.cipher_lab.app import transform


class CipherTests(unittest.TestCase):
    def test_known_vectors(self):
        self.assertEqual(transform("ATTACK AT DAWN", "LEMON", 1), "LXFOPV EF RNHR")
        self.assertEqual(transform("Lxfopv, ef rnhr!", "LEMON", -1), "Attack, at dawn!")
        self.assertEqual(transform("Zz!", "1", 1), "Aa!")
        with self.assertRaises(ValueError):
            transform("ABC", "bad-key", 1)
