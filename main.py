"""Write a deterministic, dependency-free food-combo defense entry."""

import os
from pathlib import Path

ENTRY = 'Salt-and-vinegar chips in chocolate mousse work: salty crunch and sharp tang cut the rich cocoa, like a heckler who actually improves the show.'


def main() -> None:
    output = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
