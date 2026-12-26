# The Wisp Open — xmiaano's clubhouse chalkboard

[![make.fun · u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/linjiangyu52-coder/wisp-open-golf-card-p996/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/linjiangyu52-coder/wisp-open-golf-card-p996/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)

One golf card for a round of The Wisp Open, chalked up like the
clubhouse board: the golfer's name, every hole solved, and the bytes
of each program next to its par, so the whole round reads in one
vertical pass.

| Hole | Program | Par | Bytes |
| --- | --- | ---: | ---: |
| 1 | Add what you can | 170 | 94 |
| 2 | Fizz by the rules | 234 | 197 |
| 3 | Letter count | 227 | 148 |
| 4 | Look and say | 250 | 197 |
| 5 | Roman sum | 406 | 355 |
| 6 | Number spiral | 238 | 395 |
| 7 | Game of life | 511 | 423 |
| 8 | Prime factors | 315 | 257 |
| 9 | The way out | 596 | 491 |
| 10 | The calculator | 593 | 416 |
| | **Total** | **3,540** | **2,973** |

10 of 10 holes, 567 bytes under par. Each program was checked with
the official Wisp Open kit runner on 40 random inputs per hole.

## Files

- `main.py` — the entrypoint: checks the shipped card against the
  gate (whole PNG, 1024×1024, at most 1 MiB) and writes it to
  `/output/entry.png`.
- `entry.png` — the card itself.
- `draw_card.py` — renders `entry.png` from the round's numbers
  (Pillow; run it locally to redraw the board).
