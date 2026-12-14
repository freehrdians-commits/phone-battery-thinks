"""Write the one-line entry to the grader's output folder."""

import os
from pathlib import Path

ENTRY = "At 100% you muted the family group chat; at 3%, I'm finally leaving the conversation."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
