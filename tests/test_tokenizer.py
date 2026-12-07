 
import unittest

from src.tokenizer import CharacterTokenizer


class TestTokenizer(unittest.TestCase):

    def test_encode_decode(self):
        text = "hello world"

        tokenizer = CharacterTokenizer(text)

        encoded = tokenizer.encode(text)
        decoded = tokenizer.decode(encoded)

        self.assertEqual(text, decoded)

    def test_vocabulary_is_unique(self):
        tokenizer = CharacterTokenizer("hello")

        self.assertEqual(
            len(tokenizer.vocabulary),
            tokenizer.vocab_size
        )

    def test_unknown_character(self):
        tokenizer = CharacterTokenizer("hello")

        with self.assertRaises(ValueError):
            tokenizer.encode("hello!")

    def test_unknown_token_id(self):
        tokenizer = CharacterTokenizer("hello")

        with self.assertRaises(ValueError):
            tokenizer.decode([999])


if __name__ == "__main__":
    unittest.main()
