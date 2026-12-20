"""What the Fridge Grumbles at 2 AM - make.fun entry.

Writes one line, at most 139 characters, in the voice of a tired
refrigerator being opened for the third time in the dark.
"""

import os
from pathlib import Path

ENTRY = (
    "2 AM again: third visit, same roast chicken. "
    "It hasn't respawned, evolved, or filed the appeal you're waiting for."
)


def output_dir() -> Path:
    """Pick the output folder the grader expects, with local fallbacks."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 139, "entry must fit the 139 character gate"
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
