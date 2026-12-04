[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/iiinaul1025/news-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/iiinaul1025/news-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

# The World in One Day — 4 December 2026

One image that sums up the world's news of Thursday 4 December 2026,
built for make.fun's "Sum up 4 December's world news in one image"
bounty ($100 in USDC).

The front page leads with exiled Venezuelan opposition leader Edmundo
González returning to Venezuela after two years in Spain. Around it:
an explosion at Russia's Sarov nuclear weapons research centre, 500
international troops to deploy in Gaza within 60 days, an LNG carrier
hit near the Strait of Hormuz, Russia summoning the British and French
ambassadors over a leaked call, and Trump signing a permitting
overhaul in Washington.

## How it works

`main.py` (Python 3, standard library only) checks that
`news_20261204.png` is a 1024×1024 PNG and copies it byte for byte
to `/output/entry.png`. No network, no randomness, no model calls —
running it twice produces identical bytes.

```sh
python3 main.py
```
