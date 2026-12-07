
from pathlib import Path

from src.tokenizer import CharacterTokenizer


ROOT = Path(__file__).resolve().parent.parent
INPUT_FILE = ROOT / "data" / "raw" / "input.txt"


def main():
    text = INPUT_FILE.read_text(encoding="utf-8")

    tokenizer = CharacterTokenizer(text)

    print("Vocabulary size:", tokenizer.vocab_size)
    print("Vocabulary:", tokenizer.vocabulary)

    sample = "hello world"

    encoded = tokenizer.encode(sample)
    decoded = tokenizer.decode(encoded)

    print("\nOriginal:", sample)
    print("Encoded:", encoded)
    print("Decoded:", decoded)

    print("\nReconstruction successful:", decoded == sample)


if __name__ == "__main__":
    main()
