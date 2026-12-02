"""Unit tests for secure_auth.py - positive, negative and edge cases.

Run from this folder:  python -B -m unittest -v
"""

import logging
import unittest

import secure_auth as sa

logging.disable(logging.CRITICAL)          # keep test output clean

GOOD_PW = "Correct-Horse-42!"


class FakeClock(object):
    def __init__(self):
        self.t = 1000.0

    def __call__(self):
        return self.t


class PositiveTests(unittest.TestCase):
    def setUp(self):
        self.auth = sa.AuthService()
        self.auth.register("analyst01", GOOD_PW)

    def test_P01_valid_login_succeeds(self):
        ok, msg = self.auth.authenticate("analyst01", GOOD_PW)
        self.assertTrue(ok)
        self.assertEqual(msg, "Login successful.")

    def test_P02_username_is_case_insensitive_and_trimmed(self):
        ok, _ = self.auth.authenticate("  Analyst01 ", GOOD_PW)
        self.assertTrue(ok)

    def test_P03_hash_does_not_contain_plaintext(self):
        stored = self.auth.stored_hash("analyst01")
        self.assertTrue(stored.startswith("scrypt$"))
        self.assertNotIn(GOOD_PW, stored)

    def test_P04_same_password_gets_different_salt_and_hash(self):
        self.assertNotEqual(sa.hash_password(GOOD_PW), sa.hash_password(GOOD_PW))

    def test_P05_successful_login_resets_failure_counter(self):
        for _ in range(4):
            self.auth.authenticate("analyst01", "Wrong-Password-1!")
        self.assertTrue(self.auth.authenticate("analyst01", GOOD_PW)[0])
        for _ in range(4):
            self.auth.authenticate("analyst01", "Wrong-Password-1!")
        self.assertFalse(self.auth.is_locked("analyst01"))


class NegativeTests(unittest.TestCase):
    def setUp(self):
        self.auth = sa.AuthService()
        self.auth.register("analyst01", GOOD_PW)

    def test_N01_wrong_password_generic_message(self):
        ok, msg = self.auth.authenticate("analyst01", "Wrong-Password-1!")
        self.assertFalse(ok)
        self.assertEqual(msg, sa.GENERIC_LOGIN_ERROR)

    def test_N02_unknown_user_gets_identical_message(self):
        _, msg_unknown = self.auth.authenticate("nobody99", GOOD_PW)
        _, msg_wrong = self.auth.authenticate("analyst01", "Wrong-Password-1!")
        self.assertEqual(msg_unknown, msg_wrong)

    def test_N03_weak_passwords_rejected(self):
        weak = {
            "Sh0rt!pw": "at least 12",
            "alllowercase123!": "upper-case",
            "ALLUPPERCASE123!": "lower-case",
            "NoDigitsHere!!": "digit",
            "NoSymbols12345": "symbol",
            "Password123!": "common",
        }
        for pw, expected in weak.items():
            with self.subTest(pw=pw):
                with self.assertRaises(sa.PolicyError) as cm:
                    self.auth.register("newuser", pw)
                self.assertIn(expected, str(cm.exception))

    def test_N04_password_containing_username_rejected(self):
        with self.assertRaises(sa.PolicyError):
            self.auth.register("mostafa", "Mostafa-2026-Lab!")

    def test_N05_invalid_usernames_rejected(self):
        for name in ["ab", "1startsdigit", "has space", "semi;colon", "a" * 33, "<script>"]:
            with self.subTest(name=name):
                with self.assertRaises(sa.PolicyError):
                    self.auth.register(name, GOOD_PW)

    def test_N06_duplicate_registration_rejected_generically(self):
        with self.assertRaises(sa.PolicyError) as cm:
            self.auth.register("analyst01", "Another-Good-Pw-9!")
        self.assertEqual(str(cm.exception), sa.GENERIC_REGISTER_ERROR)

    def test_N07_lockout_after_five_failures_blocks_correct_password(self):
        for _ in range(sa.MAX_FAILED_ATTEMPTS):
            self.auth.authenticate("analyst01", "Wrong-Password-1!")
        self.assertTrue(self.auth.is_locked("analyst01"))
        ok, msg = self.auth.authenticate("analyst01", GOOD_PW)
        self.assertFalse(ok)
        self.assertEqual(msg, sa.GENERIC_LOGIN_ERROR)      # lock state not disclosed

    def test_N08_tampered_hash_fails_closed(self):
        self.assertFalse(sa.verify_password(GOOD_PW, "md5$abc"))
        self.assertFalse(sa.verify_password(GOOD_PW, "scrypt$x$y$z$zz$zz"))
        self.assertFalse(sa.verify_password(GOOD_PW, None))


class EdgeCaseTests(unittest.TestCase):
    def setUp(self):
        self.clock = FakeClock()
        self.auth = sa.AuthService(clock=self.clock)

    def test_E01_empty_inputs(self):
        with self.assertRaises(sa.PolicyError):
            self.auth.register("", "")
        with self.assertRaises(sa.PolicyError):
            self.auth.register("validuser", "")
        self.assertEqual(self.auth.authenticate("", ""), (False, sa.GENERIC_LOGIN_ERROR))

    def test_E02_length_boundaries_12_and_128(self):
        self.auth.register("user012", "Aa1!" + "x" * 8)          # exactly 12
        self.auth.register("user128", "Aa1!" + "x" * 124)        # exactly 128
        with self.assertRaises(sa.PolicyError):
            self.auth.register("user011", "Aa1!" + "x" * 7)      # 11
        with self.assertRaises(sa.PolicyError):
            self.auth.register("user129", "Aa1!" + "x" * 125)    # 129

    def test_E03_1000_character_password_rejected_without_crash(self):
        huge = "Aa1!" * 250
        self.assertEqual(len(huge), 1000)
        with self.assertRaises(sa.PolicyError) as cm:
            self.auth.register("bigpass", huge)
        self.assertIn("at most 128", str(cm.exception))
        self.auth.register("bigpass", GOOD_PW)
        self.assertEqual(self.auth.authenticate("bigpass", huge), (False, sa.GENERIC_LOGIN_ERROR))

    def test_E04_unicode_password_accepted_and_nfkc_normalised(self):
        pw = "Pässwörd-Ünïcode-7"
        self.auth.register("unicodeuser", pw)
        self.assertTrue(self.auth.authenticate("unicodeuser", pw)[0])
        # Same text in decomposed form (a + combining diaeresis) must still match.
        import unicodedata
        decomposed = unicodedata.normalize("NFD", pw)
        self.assertNotEqual(decomposed, pw)
        self.assertTrue(self.auth.authenticate("unicodeuser", decomposed)[0])

    def test_E05_unicode_and_homoglyph_usernames_rejected(self):
        for name in ["usér", "аdmin", "用户名"]:              # 'а' is Cyrillic
            with self.subTest(name=name):
                with self.assertRaises(sa.PolicyError):
                    self.auth.register(name, GOOD_PW)

    def test_E06_sql_like_username_rejected(self):
        with self.assertRaises(sa.PolicyError):
            self.auth.register("admin' OR '1'='1", GOOD_PW)
        self.assertEqual(self.auth.authenticate("admin' OR '1'='1' --", GOOD_PW),
                         (False, sa.GENERIC_LOGIN_ERROR))

    def test_E07_sql_like_password_is_just_data(self):
        pw = "' OR '1'='1'; --Aa9"
        self.auth.register("sqlpw", pw)
        self.assertTrue(self.auth.authenticate("sqlpw", pw)[0])
        self.assertFalse(self.auth.authenticate("sqlpw", "' OR 1=1 --")[0])

    def test_E08_nul_byte_and_non_string_input(self):
        with self.assertRaises(sa.PolicyError):
            self.auth.register("nulluser", "Good-Pass-12\x00!")
        with self.assertRaises(sa.PolicyError):
            self.auth.register(None, GOOD_PW)
        self.assertEqual(self.auth.authenticate(None, None), (False, sa.GENERIC_LOGIN_ERROR))
        self.assertEqual(self.auth.authenticate(12345, 67890), (False, sa.GENERIC_LOGIN_ERROR))

    def test_E09_lockout_expires_after_15_minutes(self):
        self.auth.register("lockuser", GOOD_PW)
        for _ in range(5):
            self.auth.authenticate("lockuser", "Wrong-Password-1!")
        self.clock.t += sa.LOCKOUT_SECONDS - 1
        self.assertFalse(self.auth.authenticate("lockuser", GOOD_PW)[0])
        self.clock.t += 2
        self.assertTrue(self.auth.authenticate("lockuser", GOOD_PW)[0])


if __name__ == "__main__":
    unittest.main(verbosity=2)
