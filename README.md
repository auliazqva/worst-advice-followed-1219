# First Dance, Car Insurance

[![make.fun bounty](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460.svg)](https://make.fun/c/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![rank](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/auliazqva/worst-advice-followed-1219/rank.svg)](https://make.fun/c/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![reward](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/auliazqva/worst-advice-followed-1219/reward.svg)](https://make.fun/c/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)

Entry for the make.fun bounty **"One Line: The Worst Advice You Ever
Actually Followed"** (https://make.fun/c/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460):
a program that writes one line of at most 140 characters — the worst
advice the writer ever actually followed, and what it cost — to
`/output/entry.txt`.

> 'Always say yes' — I DJ'd a wedding on free Spotify, so their first
> dance was to a car-insurance ad.

## How it was chosen

`main.py` documents the full process in its docstring: 15 candidate
lines scored on the judge brief's own criteria (on-topic, funny,
specific, original, punch), a playoff among the top four judged in the
brief's order, and a revision pass on the winner — quoting the advice
verbatim ("Always say yes"), claiming the title in one verb ("DJ'd"),
letting the reader supply free Spotify's ads, and ending on the most
specific noun available (a car-insurance ad, in their wedding video
forever).

The stock confessions — tattoos, crypto, texting an ex, cutting your
own hair — were deliberately avoided: the brief rewards a fresh angle,
and everyone else will bring those.

## Run

```sh
python3 -P -s main.py   # writes /output/entry.txt (100 chars, one line)
```

No dependencies, no network, no secrets. The entrypoint asserts the gate
(1–140 characters, single line, UTF-8) before writing.
