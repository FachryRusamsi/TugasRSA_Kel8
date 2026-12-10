import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import RSA


class TestRSACore(unittest.TestCase):
    def test_gcd(self):
        self.assertEqual(RSA.gcd(48, 18), 6)
        self.assertEqual(RSA.gcd(7, 3120), 1)
        self.assertEqual(RSA.gcd(17, 3120), 1)

    def test_extended_gcd_bezout_identity(self):
        for a, b in [(7, 3120), (17, 3120), (48, 18), (5, 26832)]:
            g, x, y = RSA.extended_gcd(a, b)
            self.assertEqual(g, RSA.gcd(a, b))
            self.assertEqual(a * x + b * y, g)

    def test_mod_inverse(self):
        d = RSA.mod_inverse(7, 3120)
        self.assertEqual((d * 7) % 3120, 1)
        with self.assertRaises(Exception):
            RSA.mod_inverse(6, 3120)

    def test_is_prime(self):
        primes = [2, 3, 5, 7, 53, 61, 157, 173, 997]
        non_primes = [-5, 0, 1, 4, 6, 9, 15, 25, 100, 3233]
        for n in primes:
            self.assertTrue(RSA.is_prime(n), f"Expected {n} to be prime")
        for n in non_primes:
            self.assertFalse(RSA.is_prime(n), f"Expected {n} not to be prime")

    def test_mod_pow_matches_builtin(self):
        cases = [(11, 7, 3233), (1880, 1783, 3233), (22, 5, 27161), (33, 10733, 27161)]
        for base, exp, mod in cases:
            self.assertEqual(RSA.mod_pow(base, exp, mod), pow(base, exp, mod))

    def test_generate_keypair_validation(self):
        with self.assertRaises(ValueError):
            RSA.generate_keypair(61, 61)
        with self.assertRaises(ValueError):
            RSA.generate_keypair(60, 53)
        with self.assertRaises(ValueError):
            RSA.generate_keypair(61, 51)

    def test_vote_encrypt_decrypt_roundtrip(self):
        candidate_ids = [11, 22, 33]
        for p, q in [(61, 53), (157, 173)]:
            (e, n), (d, n_priv), n_out, phi = RSA.generate_keypair(p, q)
            self.assertEqual(n, p * q)
            self.assertEqual(n_priv, n)
            self.assertEqual(n_out, n)
            self.assertEqual(phi, (p - 1) * (q - 1))
            self.assertEqual((d * e) % phi, 1)

            for m in candidate_ids:
                c = RSA.mod_pow(m, e, n)
                self.assertNotEqual(c, m)
                decrypted = RSA.mod_pow(c, d, n)
                self.assertEqual(decrypted, m)

    def test_candidate_assets_exist(self):
        for i in range(1, 4):
            path = os.path.join(RSA.ASSETS_DIR, f"paslon{i}.jpg")
            self.assertTrue(os.path.isfile(path), f"Missing asset: {path}")


if __name__ == "__main__":
    unittest.main()
