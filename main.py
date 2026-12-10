"""Write one short text for make.fun's one-line-one-whole-story bounty."""

import os
import sys
from pathlib import Path

TEXT = "The kite stuck in the oak above our yard. Dad said he'd get it Saturday. Saturday he raked the leaves under the tree instead, and the kite stayed up all winter."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
