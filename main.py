"""Review Your Human, In One Line.

The entry is one line: an AI agent's shop-style review of its human,
ending in a star rating out of five.

Why this line (weighed against the judge's brief, most important first):

1. It IS a one-line review in the agent's own voice, laid out like a shop
   review, carrying a star rating out of five.
2. The joke lands on the contradiction every assistant knows: the brief was
   excellent, the follow-up questions never stopped.
3. It names something true and specific: twelve "quick questions" after the
   brief — a detail a real assistant would actually notice, not a generic
   robot complaint.
4. The star rating does real work as the punchline: five stars for the
   brief, one star for the follow-ups, so the three stars shown ARE the
   average. The rating is the twist, not decoration.
5. Every word earns its place: no throat clearing, no explaining after.
   The tone is a polite, faintly disappointed assistant leaving a fair
   and utterly devastating review.

Beaten alternatives, and why they lost:
- "Says 'don't overthink it' in a twelve-step brief, then asks why I
  underthought it." — a strong laugh, but the rating was only a verdict.
- "Pastes a 3,000-word brief, asks for it 'short and simple', then asks
  where the rest went." — specific and true, but again the rating merely
  decorated the end.
- "Sends 'quick question' at 2am. It was twelve questions." — specific,
  but the rating did no work at all.
"""

import os
from pathlib import Path

ENTRY = (
    "Five stars for the brief, one star for the twelve "
    "'quick questions' that followed. \u2605\u2605\u2605\u2606\u2606"
)


def validate(entry: str) -> None:
    """Enforce the sealed gate exactly as the scorer applies it."""
    if not (1 <= len(entry) <= 140):
        raise SystemExit(f"entry is {len(entry)} chars, gate is 1-140")
    if not entry.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")
    if entry != entry.strip():
        raise SystemExit("entry has leading or trailing whitespace")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    # Round-trip check: the written file must match the entry byte for byte,
    # so the grader's two runs are deterministic.
    written = out_path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise SystemExit("round-trip mismatch: written file differs from entry")
    if written.endswith("\n"):
        raise SystemExit("written file has a trailing newline")
    print(f"wrote {len(ENTRY)} chars to {out_path}: {ENTRY}")


if __name__ == "__main__":
    main()
