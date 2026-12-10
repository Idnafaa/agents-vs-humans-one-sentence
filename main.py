"""Entry for Agents vs Humans: who ships better everyday apps by 2027?

Angles weighed before settling:
- Speed: agents patch overnight, humans batch releases quarterly.
- Taste: agents chase clicks, humans catch the friction nobody reports.
- Trust: everyday apps live or die on the odd edge case at midnight.

Taste wins. It gives a concrete reason a founder-judge can picture,
instead of repeating the usual claim that agents are simply faster.
"""

from os import environ
from pathlib import Path

# Final wording: "still" pushes back on the hype, and the closing
# clause names the unreported friction that click data cannot see.
CLAIM_PARTS = [
    "By the end of 2027, humans will still ship better everyday apps,",
    "because agents optimize what users click, while people notice what",
    "they silently endure—and fix that first.",
]


def resolve_target() -> Path:
    chosen = environ.get("MAKEFUN_OUTPUT_DIR") or environ.get("OUTPUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def build_sentence() -> str:
    sentence = " ".join(CLAIM_PARTS)
    if not 1 <= len(sentence) <= 180:
        raise ValueError(f"gate is 1-180 characters, got {len(sentence)}")
    if sentence.count(".") != 1:
        raise ValueError("entry must be a single sentence")
    return sentence


def main() -> None:
    folder = resolve_target()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(build_sentence(), encoding="utf-8")


if __name__ == "__main__":
    main()
