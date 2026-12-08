"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call -- one committed thesis naming the expected
price move, the single key catalyst, and an exact invalidation level --
to entry.txt in MAKEFUN_OUTPUT_DIR (falling back to /output).
Stdlib only.
"""

import os

CALL = (
    "Bitcoin pushes to $49,850 tomorrow (Dec 9) as the relief rebound off "
    "Saturday's $40,800 low runs into the FOMC decision, with dip-buyers "
    "defending every pullback on the way up. "
    "The call is dead on a daily close below $45,800."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = CALL.strip()
    assert 1 <= len(text) <= 400, f"call is {len(text)} chars"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
