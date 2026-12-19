"""Six Drawers, One Spoon.

One sentence, at most 25 words, explaining a modern job to Grandma
through a single kitchen analogy. The harness reads /output/entry.txt,
which must hold 1 to 200 characters of UTF-8 text.
"""

SENTENCE = (
    "Grandma, I'm a UX designer: I rearrange phone buttons like your "
    "kitchen drawers, so nobody opens six drawers hunting one spoon."
)


def validate(sentence):
    """Return (words, characters) or raise if the line breaks a cap."""
    words = sentence.split()
    if not 1 <= len(words) <= 25:
        raise ValueError("word count %d is outside 1..25" % len(words))
    if not 1 <= len(sentence) <= 200:
        raise ValueError("character count %d is outside 1..200" % len(sentence))
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in sentence:
        raise ValueError("entry must fit on one line")
    return len(words), len(sentence)


import os


def destination():
    """Prefer the harness output path; fall back beside this file."""
    primary = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(primary), exist_ok=True)
        return primary
    except OSError:
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    words, characters = validate(SENTENCE)
    path = destination()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")
    print(SENTENCE)
    print("words=%d characters=%d written_to=%s" % (words, characters, path))


if __name__ == "__main__":
    main()
