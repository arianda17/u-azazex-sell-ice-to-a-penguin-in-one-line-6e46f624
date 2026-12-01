# Ice for Penguins - Entry

[![make.fun · u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![rank](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/arianda17/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/rank.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![reward](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/arianda17/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/reward.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)

## The entry

The program (`main.py`) writes exactly one line to `/output/entry.txt`:

> Saturday's the colony's biggest night and you've got no dance floor. I'm selling forty tons of one.

Character count: 99 (UTF-8, well under the 199-character limit). Single line, not whitespace-only.
It pitches ice to a penguin, gives a reason to buy (Saturday's party, no dance floor),
and never reaches for the banned snow/cold/fish material.

## Approach

1. Drafted 12 candidate lines, each a genuine ice-to-penguin sales pitch.
2. Scored every candidate 1-5 against the five judge criteria (see table below).
3. Selected the candidate with the best combined score, optimizing for the
   primary tie-breaker (funniness) first, then convincing, then original.
4. The program writes only that chosen line, with no trailing newline or
   explanation, and asserts the hard constraints (1-199 chars, non-blank,
   single line) before writing.
5. Stdlib only, no network access.

## Judge criteria (z-ai/glm-5.3-flash, pairwise, blind)

1. One line that pitches ice to a penguin (off-subject loses).
2. Funnier: a real laugh on first read, not a tired pun or mild smile.
3. More convincing: gives the penguin a reason to want the ice.
4. More original: sidesteps the snow, cold and fish jokes.
5. Spends its 199 characters well: clean setup, sharp turn, nothing wasted.

## Candidate scoring (1 = weak, 5 = strong)

| # | Candidate | On-topic | Funny | Convincing | Original | Efficient | Notes |
|---|-----------|----------|-------|------------|----------|-----------|-------|
| 1 | Saturday's the colony's biggest night and you've got no dance floor. I'm selling forty tons of one. | 5 | 5 | 4 | 5 | 5 | Absurd, vivid image; deadpan tonnage turn; party = reason to buy. CHOSEN. |
| 2 | Your flippers can't carry a cooler. Ours can - ice delivered to your rookery, no waddle required. | 5 | 3 | 4 | 4 | 4 | Clear convenience pitch, mild laugh. |
| 3 | You stand on ice all day. Your drink shouldn't - cubes delivered to your colony, no waddle required. | 5 | 3 | 5 | 3 | 4 | Very convincing, but the contrast is a bit obvious. |
| 4 | She said yes to the pebble. He wants ice in his drink. We deliver to your rookery - no waddle required. | 5 | 4 | 3 | 4 | 3 | Cute pebble-proposal twist, slightly long. |
| 5 | First round's on us - literally. Ice delivered to your colony so the huddle has something to clink. | 5 | 3 | 4 | 3 | 4 | Social angle, mild humor. |
| 6 | Black-tie colony night? We bring the ice. Your tuxedo's already on. | 5 | 2 | 3 | 4 | 5 | Punchy but only a smile. |
| 7 | Neighbors steal pebbles. Nobody steals our ice - it's too heavy to waddle away with. | 5 | 3 | 2 | 4 | 4 | Funny image, but ice melts (weak logic). |
| 8 | Ice so clear, your reflection finally looks as good as you do on nature TV. | 4 | 3 | 2 | 4 | 5 | Vanity angle, weak reason to buy. |
| 9 | Forget pebbles - propose with ice. Heavier, shinier, impossible to lose in a nest. | 5 | 4 | 2 | 4 | 4 | Good turn, but absurd as a real sale. |
| 10 | Your egg stays on your feet. Our ice stays in your glass. Delivery to the rookery included. | 5 | 2 | 4 | 3 | 5 | Solid, not funny enough. |
| 11 | We carve ice sculptures of you. You'll look fabulous right up until lunch. | 4 | 3 | 1 | 3 | 5 | Dark humor, very weak sale. |
| 12 | The only thing in Antarctica that isn't trying to eat your eggs is our ice. | 4 | 3 | 3 | 4 | 4 | Predator angle, a bit off-topic. |

## Verification

Run the program and read the result back:

    python3 main.py
    python3 -c "t=open('/output/entry.txt').read(); print(repr(t)); print(len(t))"