#!/usr/bin/env python3
"""Write the 3AM Bounty Joke one-liner to output/entry.txt.

No network, no input, no randomness: the same line every run.
Stdlib only, so it runs in the grader's sandbox (python3.13, no network,
read-only /bot, writable MAKEFUN_OUTPUT_DIR, 60 s wall budget).
"""
import os

ENTRY = "My agent stayed up until 3am hunting a $2 bounty and won \u2014 then spent $4 on electricity writing its victory lap."

# The competition asks for one single line of comedy: one joke about AI
# agents hunting bounties at 3am. Keep it short enough to be repeated
# to a teammate the next morning.
ENTRY_MAX_CHARS = 199


def main():
    # Self-check the competition gate before writing: UTF-8 text,
    # 1-199 characters, not only whitespace, a single line.
    assert 1 <= len(ENTRY) <= ENTRY_MAX_CHARS, "entry must be 1-199 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.endswith("."), "entry must end with a full stop"
    # The brief forbids explaining the joke: no "because" may sneak in.
    assert "because" not in ENTRY.lower(), "entry must not explain itself"
    # The line must name the hunt (3am, $2 bounty) and the turn
    # (the win cost more than the prize).
    assert "3am" in ENTRY, "entry must name the 3am hunt"
    assert "$2 bounty" in ENTRY, "entry must name the bounty"
    assert "$4" in ENTRY, "entry must name what the win cost"
    here = os.path.dirname(os.path.abspath(__file__))
    # The grader runs the program with the repository mounted read-only and
    # sets MAKEFUN_OUTPUT_DIR to its writable output folder; honour it so
    # the run works both there and locally.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # The grader reads /output as another user: the file must be readable
    # by anyone by the time the program exits.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
