import unittest
from validator import is_valid_username, is_valid_email


class TestValidator(unittest.TestCase):
    def test_valid_username(self):
        self.assertTrue(is_valid_username("alice99"))

    def test_too_short(self):
        self.assertFalse(is_valid_username("ab"))

    def test_non_string(self):
        self.assertFalse(is_valid_username(None))  # type: ignore[arg-type]

    def test_valid_email(self):
        self.assertTrue(is_valid_email("user@example.com"))

    def test_invalid_emails(self):
        self.assertFalse(is_valid_email("user.example.com"))
        self.assertFalse(is_valid_email(""))
        self.assertFalse(is_valid_email("   "))
        self.assertFalse(is_valid_email("@example.com"))
        self.assertFalse(is_valid_email("user@"))


if __name__ == "__main__":
    unittest.main()
