import string
import unittest

from src.random_string import ALPHAMERICS, generate_passwords


class GeneratePasswordsTest(unittest.TestCase):
    def test_default_passwords_are_twenty_characters_and_include_each_character_type(self):
        passwords = generate_passwords(n=5)

        self.assertEqual(len(passwords), 5)
        for password in passwords:
            self.assertEqual(len(password), 20)
            self.assertTrue(any(char in string.digits for char in password))
            self.assertTrue(any(char in string.ascii_uppercase for char in password))
            self.assertTrue(any(char in string.ascii_lowercase for char in password))

    def test_passwords_include_additional_characters(self):
        passwords = generate_passwords(n=5, additional_letters='!@#')

        for password in passwords:
            self.assertTrue(any(char in '!@#' for char in password))

    def test_length_must_fit_all_required_character_types(self):
        with self.assertRaises(ValueError):
            generate_passwords(length=len(ALPHAMERICS) - 1)


if __name__ == '__main__':
    unittest.main()