"""One sentence, in the keys' own voice, excusing the lockout.

The bounty asks for a single sentence: the keys locked themselves
inside, and this is their defence. The program writes that sentence
to /output/entry.txt (MAKEFUN_OUTPUT_DIR may redirect it locally).
"""
import os

SENTENCE = (
    "In our defence, you spent all morning jingling us at the cat, "
    "so we took the only day off a keyring gets and locked the door "
    "from the warm side."
)


def main() -> None:
    # The house reads /output; the env var is only for local dry runs.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
