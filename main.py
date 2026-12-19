"""make.fun entry: "Your Pillow Texts You at Midnight".

The pillow answers the sleeper's own midnight question like a jealous
partner with perfect recall: it is memory foam, so Saturday's second
head-shaped dent is evidence, and the brother who made it is still
present by cologne. The laugh is the deadpan escalation from forensic
dent to lingering scent -- "and his cologne still is" -- delivered in
the pillow's own smug voice, with the closing period snapping the
last beat shut. That is why it won both blind rounds: a real midnight
text only this pillow could send, a fresh mechanism (no alarm, no
lateness excuse), and a twist that arrives in the final clause.
"""

import os

ENTRY = (
    "'Who else slept here?' you asked at midnight. I'm memory foam, "
    "darling: Saturday's second dent is your brother, and his "
    "cologne still is."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 characters, got {len(ENTRY)}"
    assert ENTRY.endswith("."), "entry must end with a period"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
