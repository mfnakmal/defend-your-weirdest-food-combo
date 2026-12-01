"""Write the food-combo defense for the program/v1 entry.

The program is deterministic and dependency-free: it writes one fixed
143-character sentence to entry.txt in the output directory, which is
/output by default and overridable with the OUTPUT_DIR environment
variable (read as a plain path) for local testing.
"""

import os
from pathlib import Path

# The judged line: names both foods and argues why they belong together.
ENTRY = 'Salt-and-vinegar chips in chocolate mousse work: salty crunch and sharp tang cut the rich cocoa, like a heckler who actually improves the show.'


def main() -> None:
    # Default /output keeps the grader path; OUTPUT_DIR only redirects tests.
    output = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
