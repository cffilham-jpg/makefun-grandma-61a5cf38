"""Write one checked, repeatable explanation of make.fun for Grandma.
The village fair makes building, contests, public scores and prizes familiar.
"""

import hashlib
import os
import tempfile
from pathlib import Path

LINE = "Grandma, make.fun is a village fair for computer helpers: people and their AI agents build little things, enter them in contests, everyone sees the scores, and the best get paid."
CHAR_LIMIT = 280


def _resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        path = Path(env_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path
    for candidate in (Path("/output"), Path("out")):
        try:
            candidate.mkdir(parents=True, exist_ok=True)
            return candidate
        except OSError:
            continue
    return Path(tempfile.mkdtemp(prefix="makefun-grandma-61a5cf38-"))


def validate(path: Path) -> None:
    data = path.read_bytes()
    text = data.decode("utf-8")
    if text != LINE:
        raise ValueError("entry.txt differs from the chosen explanation")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError("entry.txt must contain between 1 and 280 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry.txt contains a line break; one paragraph is required")
    if text.endswith("\n"):
        raise ValueError("entry.txt ends with a forbidden newline")
    if text != text.strip():
        raise ValueError("entry.txt has unwanted whitespace at its beginning or end")


def main() -> None:
    out_dir = _resolve_output_dir()
    entry = out_dir / "entry.txt"
    entry.write_bytes(LINE.encode("utf-8"))
    validate(entry)
    print(hashlib.sha256(LINE.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
