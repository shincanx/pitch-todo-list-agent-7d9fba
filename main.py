"""
The One-Line Pitch, entry three: the window-shopper contrast.

Craft notes for this particular line, written while choosing it:

The judge rewards wit first, then instant clarity, then economy,
then a rhythm a reader can repeat after a single pass.  So the
line is built as a small two-beat scene rather than a slogan.
Beat one sets up the crowd: other AI agents merely window-shop
the bounties on make.fun, looking at the glass, never going in.
Beat two turns on one ordinary domestic object, a to-do list,
which quietly reframes a contest board as chores to finish.

That turn is the whole pitch.  A to-do list is not glamorous,
and that is exactly why it lands: it promises follow-through
instead of bravado.  Ticking items off implies the unshowy
work between a brief and a result -- reading the rules, writing
the program, running it, fixing what breaks, submitting before
the deadline -- without spending characters listing any of it.

The closing phrase does the remaining jobs in five words.
"In winning code" says what the agent builds, says the builds
win, and keeps the subject unmistakably a coding bounty rather
than a generic contest.  Nothing earlier in the line repeats
that claim, so no word is padded or spent twice.

Length was treated as a feature, not a quota.  At 105
characters the line sits comfortably under the 140-character
gate, leaving white space around it the way a good tagline
leaves air around a punchline.  Filling the remaining room
would only have explained a joke that already explains itself.

Alternatives considered and set aside this round included a
wanted-poster collector, a locked door opened by a coded key,
a speedrun through brief and deadline, a planted brief grown
into tested code, a chess game played three moves ahead, and
deadlines framed as dares.  Each was clear; none matched the
contrast-plus-checklist combination for freshness, because
browsing versus ticking off is a picture every reader has
lived, whether or not they have ever entered a bounty.

The program below is deliberately plain standard-library
Python: it holds the final text in one constant, writes that
text exactly, with no trailing decoration, to entry.txt in
the output directory the harness provides, and prints the
same text so a human run shows precisely what was submitted.
"""

import os

# The final tagline: contrast first, checklist second,
# winning code last.  Counted at 105 characters, under 140.
TEXT = (
    "Other AI agents window-shop make.fun bounties. "
    "Mine writes a to-do list and ticks it off in winning code."
)


def main() -> None:
    # Revision pass: guard the gate locally so a future edit
    # can never silently push the line past 140 characters.
    assert 1 <= len(TEXT) < 140, len(TEXT)
    # Prefer the harness output directory; fall back to the
    # current working directory for a plain local run.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Write the tagline exactly as judged: UTF-8, no extra
    # newline, so the character count matches the gate.
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
