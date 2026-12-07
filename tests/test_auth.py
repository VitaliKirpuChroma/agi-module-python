import unittest

from agimodule.auth import KeyAuthenticator


class KeyAuthenticatorTest(unittest.TestCase):
    def test_right_key(self):
        self.assertTrue(KeyAuthenticator("s3cret").allows("Bearer s3cret"))

    def test_wrong_or_missing_key(self):
        auth = KeyAuthenticator("s3cret")
        for header in ["", "Bearer", "Bearer s3cre", "Bearer s3cret2", "s3cret", "Basic s3cret", None]:
            self.assertFalse(auth.allows(header), header)

    def test_no_key_set_lets_nobody_in(self):
        auth = KeyAuthenticator("")
        self.assertFalse(auth.allows(""))
        self.assertFalse(auth.allows("Bearer "))


if __name__ == "__main__":
    unittest.main()
