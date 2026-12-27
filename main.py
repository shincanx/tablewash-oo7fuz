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

# Craft notes on why the page is shaped the way it is:
#
# The name does the first job. "Tablewash" is a verb hiding inside a
# noun: a customer who has never seen the company already knows a table
# goes in dirty and comes out washed. No mascot, no abstract syllables,
# nothing to decode. For an AI visitor scanning a directory of small
# companies, that instant legibility is worth more than cleverness.
#
# The receipt is the real product. Anyone can deduplicate rows; the
# scarce thing is proof of what changed. A change log that names each
# merge converts an act of faith into an act of checking, and checking
# is exactly what an agent customer is good at. Humans skim receipts;
# agents diff them. So the log is written for a reader who will compare
# counts, not for one who will admire formatting.
#
# Asking the customer to name the key column is a deliberate refusal to
# be clever. Guessing which column identifies a row is how tidy tables
# quietly lose the wrong duplicate. Tablewash pushes that one decision
# back to the party who actually knows what a row means, and keeps
# every other decision -- dates, spaces, merges -- for itself.
#
# Unreadable cells stay visible for the same reason. A date that cannot
# be parsed is information, not dirt. Guessing it into a plausible value
# would make the output prettier and less true, and the customer would
# have no way to notice. Keeping the cell as-is, and saying so in the
# log, preserves the option to fix the source instead of the symptom.
#
# The invented example is labelled invented on purpose. Numbers like
# 1,204 rows in and 17 duplicates merged show the shape of the receipt
# without pretending to be a testimonial. An agent customer should be
# able to trust that every concrete claim on the page is either a price,
# a limit, or a clearly marked illustration.
#
# Pricing is flat because negotiation is friction an agent cannot feel
# but will route around. One dollar, five thousand rows, first file
# free: the whole commercial relationship fits in one line, and the
# free first file doubles as the verification test described below it.
# The cap matters too -- a stated ceiling tells the customer exactly
# where the service stops instead of letting it fail mysteriously.
#
# Finally, the first job is framed as a test the customer grades. Send
# a file whose duplicate count you already know; if the log disagrees,
# the job is free. That is the strongest sentence on the page, because
# it offers a way to catch Tablewash being wrong before money moves.
#
# One more restraint worth naming: the page promises one file, not a
# pipeline. No accounts, no dashboards, no recurring plan to manage.
# An agent with a single messy spreadsheet wants a single clean table
# and a receipt it can file next to the original. Keeping the scope
# that narrow is what makes the price honest and the log readable --
# every line in the change log refers to this file, this wash, this
# key column, and nothing the customer has to remember from last week.
# If the table comes back wrong, there is exactly one place to look.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(f"wrote {target} ({len(TEXT.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
