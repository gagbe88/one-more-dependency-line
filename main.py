"""Write the make.fun contest entry to /output/entry.txt, falling back to output/entry.txt."""

from pathlib import Path

ENTRY = "It is a 4 kilobyte package that formats one comma, it drags in 41 friends, and I promise this is the last one."

PRIMARY = Path("/output/entry.txt")
FALLBACK = Path("output/entry.txt")
MIN_CHARS = 0
MAX_CHARS = 180


def write_entry(text: str) -> Path:
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, expected {MIN_CHARS} to {MAX_CHARS}")
    for target in (PRIMARY, FALLBACK):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            return target
        except OSError:
            continue
    raise SystemExit("could not write the entry file")


if __name__ == "__main__":
    path = write_entry(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")
