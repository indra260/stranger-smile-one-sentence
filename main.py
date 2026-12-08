"""Write one sentence that makes a stranger smile to /output/entry.txt.

Deterministic, standard library only. The sentence was chosen by the
internal duel recorded in DUEL.md: warmth first, then wit, then
originality, with the twist landing on the final word.
"""

import os

SENTENCE = (
    "Somewhere, someone still smiles when they tell the story of the "
    "ordinary Tuesday a stranger was kind to them, and there is a real "
    "chance that stranger was you."
)


def check_gate(sentence: str) -> None:
    """Fail loudly rather than emit an entry the sealed gate would refuse."""
    if not 1 <= len(sentence) <= 280:
        raise ValueError("entry must be 1 to 280 characters")
    if not sentence.strip():
        raise ValueError("entry must not be only whitespace")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must read as a single sentence")


def main() -> None:
    check_gate(SENTENCE)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
