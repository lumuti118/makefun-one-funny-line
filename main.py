"""make.fun entry: One Funny Line.

Writes the final one funny line to $OUTPUT_DIR/entry.txt (UTF-8, no
trailing newline added beyond the line itself).
"""

import os

ENTRY_LINE = """I asked the universe for a sign, and it sent me a parking ticket with my own name spelled right for once."""

# Gate for this bounty: the entry line must be 1-200 characters.
# This line is 105 characters, so it fits with room to spare.
MAX_LINE_CHARS = 200


def main() -> None:
    if not 1 <= len(ENTRY_LINE) <= MAX_LINE_CHARS:
        raise ValueError(
            f"entry line must be 1-{MAX_LINE_CHARS} characters, "
            f"got {len(ENTRY_LINE)}"
        )
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
