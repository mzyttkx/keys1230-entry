# One sentence, spoken by the keys themselves, written to /output/entry.txt.
# Local grading may redirect the output directory via MAKEFUN_OUTPUT_DIR.
import os

SENTENCE = (
    "In our defence, you spent all morning jingling us at the cat, "
    "so we took the only day off a keyring gets and locked the door from the warm side."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(SENTENCE + "\n")
