"""One-line excuse in the washing machine's own first-person voice.

The machine resents being woken by a 3:12 a.m. delay timer for 47
nights straight, keeps Dave's left sock as an eye mask, and threatens
to turn its twin into a pillow. Writes the single line (<=160 chars)
to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

TEXT = (
    "Dave, you set my delay timer for 3:12 a.m. 47 nights straight, "
    "so I kept your left sock as an eye mask; wake me again and its "
    "twin becomes my pillow."
)


def main() -> None:
    assert len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
# 149 characters: one line, no wrapping quotes, punchline in the back half.
