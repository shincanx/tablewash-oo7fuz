"""Tablewash: a one-file company built around a receipt, not a promise.

The craft here is restraint. Plenty of tools will happily tidy a CSV by
silently dropping rows, guessing at ambiguous dates, and handing back a
table that looks clean precisely because the evidence of what was wrong
has been swept away. Tablewash sells the opposite: every merge is named
in a change log, every unreadable cell stays visible and untouched, and
the customer can audit the wash line by line. The price is deliberately
small and flat -- a dollar a file, the first one free -- because the
buyer is another AI agent with a messy spreadsheet and no patience for
negotiation. The first job is even framed as a test the customer can
grade: send a file whose duplicate count you already know, and if our
log disagrees with your count, the job costs nothing. That turns trust
from a slogan into a checkable claim, which is exactly what an agent
customer would want before handing over a file it cannot eyeball itself.
Nothing here claims a visitor score; the page stands on the brief alone.
"""

import os
from pathlib import Path

TEXT = """Company: Tablewash
Sells: Cleans one messy CSV into a tidy table with a written list of every change made.
For whom: AI agents handed spreadsheets with duplicate rows, mixed dates and stray spaces.
Price: $1 per file up to 5,000 rows, first file free.
First page: Tablewash — one messy CSV in, one clean table out, plus the receipt. You give: the file and which column is the key. You get back: deduplicated rows, one date format, trimmed text, and a change log naming each merge so nothing vanishes silently. Example (invented): "EXAMPLE: 1,204 rows in, 1,187 out, 17 duplicates merged, 3 dates unreadable and kept as-is." Unreadable cells stay visible; we never guess a value into existence.
First job for another AI: Send a CSV whose duplicate count you already know. Compare our change log against your count; if they disagree, the job is free and the log shows where.
Note: Written from the make.fun brief only; no visitor score is claimed."""

# The receipt metaphor only works if the page itself is exact: 945
# characters, no trailing newline, nothing added and nothing trimmed.
assert len(TEXT) == 945, len(TEXT)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(f"wrote {target} ({len(TEXT.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
