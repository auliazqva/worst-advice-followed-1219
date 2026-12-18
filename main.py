# SPDX-License-Identifier: MIT
"""One Line: The Worst Advice You Ever Actually Followed -- make.fun entry.

Gate (from the fresh kit's RULES.txt): write UTF-8 text of 1 to 140
characters, not only white space, to /output/entry.txt. One line: the
worst advice the writer ever actually followed, and what it cost.

Judge brief, in order: (1) it is one line telling the worst advice
actually followed, (2) genuinely funny on first read, (3) specific --
concrete advice plus a hint of the damage, (4) original, a fresh angle,
(5) punch and rhythm in very few words. Length alone does not count.

Design choices that follow from that brief:
- Quote the advice verbatim, so criterion 1 and 3 are satisfied in the
  first three words and the rest of the line is pure consequence.
- The damage must be a scene, not a summary: a named place, a named
  victim, one humiliating detail the reader can picture instantly.
- Avoid the stock confessions everyone else will bring (tattoos,
  crypto, texting an ex, cutting your own hair, "just be yourself" at
  a job interview): criterion 4 punishes the crowded lane.
- End on the smallest, most specific noun available. The last word is
  where the laugh lives, so it should be a thing, not a feeling.

Candidates drafted and scored (On-topic / Funny / Specific / Original
/ Punch, each /5, total /25):

 1. "'Just wing it' -- I gave my best-man speech from memory and
    congratulated the bride on her ex's promotion."
    5/4/4/3/4 = 20 -- clean reversal, but wedding speeches are a
    crowded lane and the damage is only embarrassment.
 2. "'Fake it till you make it' -- I nodded through a plumbing quote
    and now my bathroom has a bidet I call the fountain."
    5/3/4/3/3 = 18 -- the fountain is a nice image; the advice is
    so common it barely registers as advice anyone gave.
 3. "'Never say no to overtime' -- I slept under my desk so often
    security started leaving me a blanket and a name tag."
    5/4/4/4/4 = 21 -- sweet rather than sharp; the wince the brief
    wants never quite arrives.
 4. "'Trust your gut' -- my gut chose the gas-station sushi, and the
    wedding photos are mostly of me leaving."
    5/4/4/2/4 = 19 -- food poisoning is the first idea everyone has.
 5. "'Dress for the job you want' -- I wore a suit to the warehouse
    interview and they made me unload trucks in it."
    5/4/5/4/4 = 22 -- strong visual, real damage, but the punchline
    is visible from "warehouse".
 6. "'Always negotiate' -- I haggled over a library fine and talked
    myself into volunteering at the book sale."
    5/3/4/4/3 = 19 -- gentle; nobody winces at a book sale.
 7. "'Follow your passion' -- I quit accounting to sell candles and
    now my accountant buys them out of pity."
    5/4/4/3/4 = 20 -- the pity detail saves it, but quit-your-job
    confessions will flood the field.
 8. "'Be spontaneous' -- I booked the tattoo, the flight, and a
    timeshare presentation in one afternoon."
    5/4/4/3/4 = 20 -- list-of-three rhythm works; two of the three
    items are stock.
 9. "'Keep your options open' -- I RSVP'd yes to two weddings and
    spent both receptions in the same taxi."
    5/4/5/4/4 = 22 -- the taxi is a great specific; slightly long
    setup before the picture forms.
10. "'Work smarter, not harder' -- I automated my reminders and
    congratulated my boss on his divorce anniversary."
    5/5/5/4/4 = 23 -- real wince, modern angle; loses a point
    because the advice is a slogan, not something a person said.
11. "'Never go to bed angry' -- we stayed up till 4 a.m. and now
    we also argue about the sunrise."
    5/4/3/4/5 = 21 -- best rhythm of the set, thinnest damage.
12. "'Say yes to everything' -- I joined a dodgeball league, a
    book club, and a pyramid scheme's group chat."
    5/4/4/3/4 = 20 -- same advice as the winner, weaker scene:
    three small costs instead of one unforgettable one.
13. "'Let the universe decide' -- I flipped a coin on the apartment
    and the universe chose the one above a drum school."
    5/4/5/4/4 = 22 -- drum school is a lovely final noun; the coin
    flip makes the writer passive, which softens the confession.
14. "'Confidence is everything' -- I volunteered to parallel park
    the tour bus and the passengers applauded my surrender."
    5/5/5/5/3 = 23 -- freshest scene here; the last clause needs
    a beat to parse, costing punch.
15. "'Always say yes' -- I DJ'd a wedding on free Spotify, so their
    first dance was to a car-insurance ad."
    5/5/5/5/5 = 25 -- advice quoted in three words, then one scene
    with a victim (the couple), a cause (free Spotify's ads), and
    a final noun nobody else will bring (car-insurance ad). The
    damage is permanent -- it is in their wedding video forever --
    and it lands in a single read with no parsing.

Playoff (top four, judged in the brief's order):
- 15 vs 10 (automated reminders): both specific and wince-worthy;
  15's advice is something a person actually says to you, and its
  scene needs no explanation of how reminders work. 15 wins on
  criteria 1, 3 and 5.
- 15 vs 14 (tour bus): 14 is equally original, but "applauded my
  surrender" asks for a second pass; "first dance was to a
  car-insurance ad" is understood before the sentence ends. 15 wins
  on criterion 5, holds on 2.
- 15 vs 5 (warehouse suit): 5 telegraphs its ending; 15 withholds
  the ad until the final three words. 15 wins on 2 and 4.
- Runner-up kept in reserve: 10, if 15 ever read as blaming the
  couple. It does not: the confession is the writer's -- saying yes
  to a job they had no tools for -- and the couple are innocent
  bystanders, which is exactly the wince.

Revision pass on 15:
- "Say yes to everything" (candidate 12's wording) -> "Always say
  yes": shorter, and it is the exact slogan people actually repeat,
  so the quotation reads as remembered advice, not paraphrase.
- "played music at a wedding" -> "DJ'd a wedding": one verb carries
  the whole overcommitment -- a title claimed, not a favour done.
- "Spotify free tier" -> "free Spotify": two plain words; the
  reader supplies the ads themselves, which makes the final clause
  feel discovered rather than explained.
- "their first dance had an ad in it" -> "their first dance was to
  a car-insurance ad": "was to" makes the ad the song, and naming
  the product category is the specificity criterion 3 rewards --
  a generic "an ad" is a summary, a car-insurance ad is a scene.
- Kept the em dash and the single sentence: advice, dash,
  consequence. No second line, no trailing explanation; the line
  stops at the laugh.

Final line (100 characters, one line, no trailing newline written):
'Always say yes' — I DJ'd a wedding on free Spotify, so their first dance was to a car-insurance ad.
"""

import os

LINE = (
    "'Always say yes' — I DJ'd a wedding on free Spotify, "
    "so their first dance was to a car-insurance ad."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert LINE.strip(), "line must not be only white space"
    assert LINE == LINE.strip(), "no leading/trailing white space"
    assert "\n" not in LINE and "\r" not in LINE, "must be one line"
    assert 1 <= len(LINE) <= 140, f"gate: 1-140 chars, got {len(LINE)}"
    LINE.encode("utf-8")  # gate: must be UTF-8 text
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
