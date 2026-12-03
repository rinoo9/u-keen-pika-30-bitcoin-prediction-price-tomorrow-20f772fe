"""Bitcoin price forecast entry for the make.fun bounty.

Forecast logic
--------------
Bitcoin slid from $61,700 to $54,900 in a week, including an 8% down day,
so the call is a partial mean-reversion bounce rather than a new high:
sellers look exhausted near the $51,300 weekly low, dip buyers step in,
and price recovers part of the drop to the mid-$56k area by the close of
Sunday 6 December 2026 ($56,300). The call is invalidated by a daily
close below $51,300, which would mean the weekly low gave way and the
slide is continuing instead of exhausting.

The program is deterministic: it writes the fixed forecast text held in
ENTRY_TEXT to /output/entry.txt, so every run produces byte-identical
output.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Bitcoin closes Sunday 6 December at $56,300. After sliding from "
    "$61,700 to $54,900 in a week, down 8% in a day, sellers are exhausted "
    "near the $51,300 weekly low and dip buyers step in for a partial "
    "bounce to the mid-$56k area. A daily close below $51,300 kills the call."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
