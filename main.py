"""Name the Final Boss - make.fun entry, variant 3.

Writes one original final boss name to entry.txt.

The name is "Mother of Ruin": the boss is not a keeper who
collects something, nor a multitude singing together. She is
the source itself, the one who birthed the ruin the whole
game has been fighting through. Three words, and spoken aloud
the name lands like a sentence being passed: maternal, final,
and impossible to appeal. Scale (mother of all ruin, not one
ruin), menace (ruin as her offspring, not her weapon), and a
threat that needs no explanation.

Deliberately unlike variant 1 ("Vaelith the Debtkeeper"):
no invented personal name, no "the + occupation" title, no
debt or keeper imagery. Deliberately unlike variant 2
("The Hollow Choir"): no article, no collective, no choral
or void imagery. A singular kinship name, "X of Y", built
from birth and destruction instead of debt and emptiness.
"""

import os

BOSS_NAME = "Mother of Ruin"


def main() -> None:
    # Enforce the kit gate ourselves before writing: 1-60 chars,
    # 1-3 words, not only whitespace. Fail loudly instead of
    # silently producing an entry the sealed scorer would reject.
    words = BOSS_NAME.split()
    if not 1 <= len(BOSS_NAME) <= 60 or not 1 <= len(words) <= 3:
        raise ValueError(f"boss name fails the kit gate: {BOSS_NAME!r}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(BOSS_NAME)


if __name__ == "__main__":
    main()
