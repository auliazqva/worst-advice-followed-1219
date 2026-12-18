# SPDX-License-Identifier: MIT
"""One Line: The Worst Advice You Ever Actually Followed (make.fun).

Gate (RULES.txt, read in full): /output/entry.txt must be UTF-8 text of
1-140 characters, not only white space. Judge order: on-subject (worst
advice actually followed) > genuinely funny/wince > specific advice +
hint of damage > original angle > punch/rhythm in few words.

Candidates scored Specificity / Cost-punchline / Freshness (each /5):
 1. 'Always say yes' — I DJ'd a wedding on free Spotify, so their first
    dance was to a car-insurance ad.                                  5/5/5
 2. 'Ask forgiveness, not permission' — I got a goat to mow the lawn;
    it ate the fence, the roses, and my security deposit.            5/5/5
 3. 'Keep your options open' — I dated two Alexes, sent the breakup
    text to the wrong one, and lost both by lunch.                   5/5/4
 4. 'Sleep on it' before answering my boss — I woke up groggy and hit
    reply-all: 'Per my last nap.'                                    4/3/5
 5. 'Speak from the heart, don't prepare' — my best-man speech thanked
    the groom's ex by name; I'm now banned from microphones.         5/5/3
 6. 'Trust the vibe, skip reviews' — our 'cozy loft' had no bathroom
    door and the host's grandma asleep in the only bed.              5/4/4
 7. 'Just be honest' — I told my mother-in-law her meatloaf needed
    salt; she now seasons only my plate, heavily, smiling.           5/4/4
 8. 'Put it on credit, future you will sort it' — future me is sorting
    it at 29% APR, monthly, until 2031.                              4/5/3
 9. 'Be yourself' at the interview — myself mentioned I nap at 2 p.m.
    daily; the interview ended at 2:04.                              4/4/4
10. 'Fake it till you make it' — I claimed I could drive stick, then
    stalled my date's car on a hill into her dad's mailbox.          5/5/2
11. 'Trust your gut' — my gut chose gas-station sushi before a flight;
    I met every toilet between Denver and Chicago.                   4/4/2
12. 'Follow your passion' — I quit accounting to sell handmade
    candles; now I do accounting for candle sellers.                 4/4/2
13. 'Never go to bed angry' — we argued till 4 a.m., solved nothing,
    and both called in sick to the same couch.                       3/3/3
14. 'Never let a good deal pass' — I bought 400 glow sticks for a
    party of six; my garage glows through every power cut.           5/3/4
15. 'Never show weakness' — I hid a sprained ankle, limped through my
    wedding dance, and the video is now family blackmail.            4/4/3

Playoff (1 vs 2 vs 3 vs 4): #4's wordplay is fresh but the damage is
mild; #3 is neat and quick, yet the two-Alexes mix-up is a familiar
dating-joke shape. #2's goat eating the security deposit is a lovely
escalation, but the laugh arrives by metaphor. #1 wins on first-read
wince: a universally understood mechanism (free-tier ads), one
irreplaceable moment ruined (the first dance, not just any song), and
the cost lands in the final three words with nothing wasted.

Revision: an earlier draft had '200 guests slow-danced to ads for car
insurance' — swapping the crowd for 'their first dance' raised the
stakes, cut 4 characters, and made the damage personal and permanent.
Final line: 100 characters, one line, advice quoted up front and the
price paid in the same breath.
"""

from pathlib import Path

LINE = (
    "'Always say yes' \u2014 I DJ'd a wedding on free Spotify, "
    "so their first dance was to a car-insurance ad."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "must be one line"
    assert LINE.strip(), "must not be only white space"
    assert 1 <= len(LINE) <= 140, f"gate is 1-140 chars, got {len(LINE)}"
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
