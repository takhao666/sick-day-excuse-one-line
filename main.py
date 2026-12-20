"""Sick Day Excuse: writes one funny line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry, I can't come in — my toddler sneezed directly into my open "
    "mouth at breakfast, so I'm a loading screen stuck at 99% for whatever she has."
)
MAX_CHARS = 160


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    try:
        default.mkdir(parents=True, exist_ok=True)
        probe = default / ".write-test"
        probe.touch()
        probe.unlink()
        return default
    except OSError:
        return Path("./output")


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, limit {MAX_CHARS}"
    assert "\n" not in LINE, "entry must be a single line"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
