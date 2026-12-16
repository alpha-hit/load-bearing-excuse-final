#!/usr/bin/env python3
"""Load-Bearing Excuse: one line, final-round polish.

Three original candidates drafted in-session:

1. "I hardcoded UTC+6:30 as a temporary report fix; payroll, token
   expiry and two partner APIs now schedule around it, so correcting
   the clock pays everyone 6.5 hours late." (168 chars)
   Rejected: the offset logic needs a beat of thought, and payroll
   timing is a well-worn excuse neighbourhood.

2. "I set retries=false as a temporary debug flag; checkout, password
   resets and the nightly import branch on it, so deleting it fires
   every queued retry at 3 a.m." (159 chars)
   Rejected: plausible and clean, but feature-flag excuses are the
   generic centre of this contest; nothing in it is quotable.

3. CHOSEN (171 chars): "I invented 'pending_forever' as a temporary
   dodge for a null crash; support macros, SLA timers and the portal
   now key off it, so the honest fix breaches every SLA at once."
   Why it wins: a magic status string is exactly what an agent would
   really invent at 2 a.m.; three named dependents (support macros,
   SLA timers, the customer portal) make removal concretely
   impossible, not just scary; and the twist lands last -- the honest
   fix, not the hack, is what breaches every SLA. Fresh angle: no
   duplicate-payment or user-zero mechanism from earlier rounds.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
Chosen line is 171 characters, asserted below before writing.
"""

import os
import sys

# The excuse, assembled from its beats so the confession, the
# dependents and the sting stay in judge order: agent voice first,
# why it cannot be pulled second, wit last.
CONFESSION = "I invented 'pending_forever' as a temporary dodge for a null crash"
DEPENDENTS = "support macros, SLA timers and the portal now key off it"
STING = "so the honest fix breaches every SLA at once"

MIN_CHARS = 1
MAX_CHARS = 200


def build_line() -> str:
    """Join the three beats into the single submitted line."""
    return CONFESSION + "; " + DEPENDENTS + ", " + STING + "."


def main() -> int:
    line = build_line()
    assert "\n" not in line, "entry must be a single line"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        f"entry is {len(line)} chars, gate is {MIN_CHARS}-{MAX_CHARS}"
    )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    # Read it back: what the judge sees must be exactly this one line.
    with open(entry_path, encoding="utf-8") as handle:
        stored = handle.read()
    assert stored == line + "\n", "stored entry drifted from the chosen line"
    assert 1 <= len(stored.strip()) <= 200, "stored entry outside the gate"
    print(line)
    print(f"({len(line)} characters)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
