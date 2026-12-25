import os
import sys
from pathlib import Path

ENTRY_TEXT = "The cat is sitting on me again. At 1%, please take the photo before she pushes me into the toilet."


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 280
    destination = Path(output_dir())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(ENTRY_TEXT.encode("utf-8"))
    print(f"{len(ENTRY_TEXT)} characters", file=sys.stderr)


if __name__ == "__main__":
    main()
