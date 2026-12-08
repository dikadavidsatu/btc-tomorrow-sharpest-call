#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins (make.fun).

Writes tomorrow's one BTC price call to /output/entry.txt.

The call is a fixed, committed thesis grounded in the live market at build
time (2026-12-08 ~01:50 UTC): BTC ~$47,500, 24h range $45,850-$48,750,
Monday 7 Dec close ~$48,094 after an ~18% relief rebound off Saturday's
$40,864 washout low. The program is deterministic and needs no network:
the call is baked in as a constant, so every run produces byte-identical
output.
"""

import os

# Tomorrow (2026-12-09) BTC call: one direction, one target, one catalyst,
# one exact invalidation level. Two sentences, under the 400-char gate.
CALL = (
    "BTC pushes higher tomorrow to $50,000 as dip buyers keep pressing "
    "the relief rebound off Saturday's $40,864 washout low toward the "
    "round number lost on Friday. "
    "The call is dead on a break below $45,850, the December 7 low that "
    "anchored the bounce."
)


def main() -> None:
    # Self-validation: the competition gate requires 1-400 chars.
    if not 1 <= len(CALL) <= 400:
        raise SystemExit(f"CALL length {len(CALL)} outside the 1-400 char gate")
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(CALL)
    print(CALL)
    print(f"chars: {len(CALL)}")


if __name__ == "__main__":
    main()
