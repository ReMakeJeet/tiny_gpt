 
import json
from pathlib import Path


class CharacterTokenizer:

    def __init__(self, text: str):
        # Discover every unique character.
        self.vocabulary = sorted(set(text))

        # Character -> integer
        self.stoi = {
            character: index
            for index, character in enumerate(self.vocabulary)
        }

        # Integer -> character
        self.itos = {
            index: character
            for character, index in self.stoi.items()
        }

    @property
    def vocab_size(self):
        return len(self.vocabulary)

    def encode(self, text: str) -> list[int]:
        result = []

        for character in text:
            if character not in self.stoi:
                raise ValueError(
                    f"Unknown character: {repr(character)}"
                )

            result.append(self.stoi[character])

        return result

    def decode(self, token_ids: list[int]) -> str:
        result = []

        for token_id in token_ids:
            if token_id not in self.itos:
                raise ValueError(f"Unknown token ID: {token_id}")

            result.append(self.itos[token_id])

        return "".join(result)

    def save(self, path: str | Path):
        data = {
            "vocabulary": self.vocabulary,
            "vocab_size": self.vocab_size
        }

        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
if __name__ == "__main__":
    main()