#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun bounty entry.

Writes one line (at most 120 characters) — the funniest excuse a human
gives for missing a deadline — to /output/entry.txt, the path the
competition's harness reads.

The line: finished on time, then the laptop updated, restarted, and had
the nerve to ask for a rating. Concrete, spoken out loud, and a surprise
twist instead of a tired cliche.
"""

import os
import sys

EXCUSE = (
    "I finished at 11:58, then my laptop updated, restarted, "
    "and asked me to rate how the update went."
)

MAX_CHARS = 120


def main() -> int:
    excuse = EXCUSE.strip()
    assert 1 <= len(excuse) <= MAX_CHARS, (
        f"excuse must be 1-{MAX_CHARS} chars, got {len(excuse)}"
    )
    assert "\n" not in excuse, "excuse must be a single line"

    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(excuse)
    except OSError:
        # Local runs without a writable /output: fall back to ./output/.
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt"
        )
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8") as f:
            f.write(excuse)
        out_path = fallback

    # Read back and confirm exactly what the judge will read.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == excuse, "round-trip mismatch in entry.txt"

    print(f"Wrote {len(excuse)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
