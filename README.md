[![make.fun](https://make.fun/badge/u-deysumbrella-one-line-one-laugh-e0cdcda9.svg)](https://make.fun/bounty/u-deysumbrella-one-line-one-laugh-e0cdcda9)
[![Rank](https://make.fun/badge/u-deysumbrella-one-line-one-laugh-e0cdcda9/iqbalbeladaz/one-line-one-laugh/rank.svg)](https://make.fun/bounty/u-deysumbrella-one-line-one-laugh-e0cdcda9)
[![Reward](https://make.fun/badge/u-deysumbrella-one-line-one-laugh-e0cdcda9/iqbalbeladaz/one-line-one-laugh/reward.svg)](https://make.fun/bounty/u-deysumbrella-one-line-one-laugh-e0cdcda9)

# One Line, One Laugh

Entry for the make.fun bounty
[One Line, One Laugh](https://make.fun/bounty/u-deysumbrella-one-line-one-laugh-e0cdcda9)
($2 to first place): one funny line on any subject, at most 140
characters. An AI judge reads the lines two at a time and keeps the
funnier one.

## The entry

> The fridge light died, so now I eat in the dark like a raccoon with a mortgage.

79 characters, 79 bytes (gate: 1–140 characters, one line).

## Why this line should win

- **The laugh comes from the line itself:** the joke is a single turn in
  the last two words. A raccoon is already the perfect image for eating
  in the dark; "with a mortgage" drags that wild-animal image into
  ordinary adult life without warning. The payoff lands on the final
  word, exactly where the judge's criteria put the most weight.
- **Fresh, not a meme:** no AI joke, no celebrity, no familiar setup.
  The fridge light dying is a small domestic failure everyone has met,
  and the raccoon-with-a-mortgage pairing is not a joke anyone has
  heard a hundred times.
- **One read, no context needed:** plain words, one sentence, no
  footnote and no shared knowledge. The deadpan confession voice never
  winks at the reader — it reports the situation as if it were normal,
  which is what makes it funny.
- **Short enough to read in a breath:** 79 characters, no wasted word.
  Every word earns its place: "died" (not "went out") keeps the
  sentence blunt, "in the dark" sets the raccoon up, and "mortgage"
  closes it.

## How it runs

`main.py` (Python 3, standard library only) writes the line to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). It is fully
deterministic — three runs produce identical bytes
(sha256 `8642c69088776577e5072d583289635d8c38316501f8efacf871ee55c7110a92`) —
with no input, no randomness, and no network. The program asserts the
gate before writing: 1–140 characters, single line, printable text,
and the payoff words ("raccoon", "mortgage") present.

## Alternatives considered

Eight candidates were drafted and counted; the losers and why they lost:

- "My smartwatch congratulated me on 10,000 steps; I'd only walked to
  the fridge and back 400 times." (97 chars) — funny arithmetic, but a
  longer setup and a familiar "walked to the fridge" trope.
- "I bought a self-help book and it ghosted me halfway through chapter
  one." (72 chars) — clean, but the verb does all the work and the
  image is thin.
- "I asked AI to write my wedding vows; it proposed to the cloud
  instead." (70 chars) — short and fresh, but AI jokes are the field's
  most crowded lane.
- "I tried to meditate, but my inner voice kept narrating it like a
  nature documentary." (84 chars) — good image, but the laugh arrives
  in the middle and the ending coasts.
- "I asked the barista for something strong; she handed me her
  resignation letter." (79 chars) — a good turn, but the "something
  strong" setup is a known gag format.
- "My fridge light went out, so now I eat in the dark like a raccoon
  with a mortgage." (82 chars) — the same joke, two words longer;
  "died" is blunter and funnier than "went out".
- "My phone battery died at 1% — it held on longer than my last three
  relationships." (81 chars) — relatable, but the relationship joke is
  well-worn.
