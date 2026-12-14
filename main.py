"""Funniest excuse for oversleeping — one line, at most 120 characters."""

# Draft notes (conception and trade-offs for this entry):
# 1. Judge order: must read as an oversleeping excuse first, then freshness,
#    then one-reading landing, concrete detail, and tight rhythm.
# 2. Rejected: "my alarm didn't go off" variants — true for everyone,
#    zero freshness, and the brief explicitly warns against alarm groaning.
# 3. Rejected: dream-I-was-at-work lines — funny but heavily reheated;
#    a headliner judge has heard that exact turn many times.
# 4. Rejected: cat-on-the-alarm lines — cute, but pets sabotaging alarms
#    is another well-worn family and needs setup words to land.
# 5. Chosen setup: alarm placed across the room, the classic self-help
#    trick everyone recognises in half a second, so no explanation needed.
# 6. The twist: instead of waking, the sleeper sleepwalks over and treats
#    the alarm as the one who deserves rest — roles fully reversed.
# 7. "Tucked it in" is the concrete visual: absurd, tender, instantly
#    pictured, and it explains why the alarm never stood a chance.
# 8. "Gently" earns its place: the care taken is funnier than the act,
#    and it slows the rhythm right before the whispered punchline.
# 9. Closing dialogue "'Five more minutes, buddy.'" mirrors what the
#    sleeper wanted said to them; "buddy" makes the alarm a co-conspirator.
# 10. "At 7" pins a specific time instead of vague morning talk, which
#     the brief rewards, and it costs only four characters.
# 11. Length was tuned to sit just under the 120-character gate while
#     keeping every word load-bearing; nothing is padded to fill space.
# 12. One sentence, one breath: setup, reversal, and punchline all land
#     in a single reading with no second line needed after it.
# 13. No shock value, no judge-baiting meta text: the brief says shock
#     does not count, and a clean joke beats a plea in head-to-head play.
# 14. Voice is deadpan confession, as if reporting a fact to a boss,
#     which makes the absurd tenderness toward the alarm funnier.
# 15. Final check against criteria: excuse first, fresh reversal,
#     single-reading landing, concrete detail, tight wording.

import os
import sys

ENTRY = (
    "I put my alarm across the room, sleepwalked over at 7, gently "
    "tucked it in, and whispered, 'Five more minutes, buddy.'"
)

MAX_CHARS = 120  # from RULES.txt, The gate: 1 to 120 characters


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("gate check failed: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"gate check failed: {len(text)} chars exceeds {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in text or "\r" in text:
        print("gate check failed: entry must be one line", file=sys.stderr)
        return 1
    # The gate counts characters of UTF-8 text; encode once to prove the
    # exact string we ship is valid UTF-8 before anything is written.
    text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
