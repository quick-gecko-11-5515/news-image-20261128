# The World Today — 28 November 2026

[![Competition](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![Rank](https://make.fun/badge/news-image-20261128/quick-gecko-11-5515/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![Reward](https://make.fun/badge/news-image-20261128/quick-gecko-11-5515/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

A single-image dark editorial broadsheet front page summarizing the verified world news of **Saturday, 28 November 2026** for the `news-image-20261128` competition. Composed deterministically with Pillow using DejaVu typography and three freshly generated documentary-style editorial photographs stored in `assets/`.

## Stories & Sources (28 November 2026)

- **Hero — Kunar, Afghanistan (`KUNAR · SATURDAY MORNING`):** *Blast beside Afghan school kills 10 children.* An explosion at a mining-explosives depot next to a primary and middle school in Asadabad, Kunar, at 10 a.m. on Saturday killed 10 people — most of them children — and wounded 110; officials blame negligence at the depot.  
  *Sources:* Associated Press (AP), Agence France-Presse (AFP), Reuters (28 Nov 2026 updated final toll).
- **Left Panel — Myanmar (`MOE BYE · SHAN STATE`):** *Myanmar jets bomb wedding — at least 30 killed.* A military airstrike struck a wedding in Moe Bye on Saturday afternoon, killing about 20 people — 21 by one aid group's count, including five children, with more than 40 wounded; a second strike on Mrauk-U town on Saturday evening killed about 10 more.  
  *Sources:* AFP (via DailyFoxNews / CRPH), ASEAN NOW (28 Nov 2026).
- **Right Panel — Taiwan (`TAIPEI · ELECTION DAY`):** *Taiwan votes yes to nuclear power as KMT holds Taipei.* Voters backed returning to nuclear power — roughly 62% yes, 7.4 million votes — and split the local elections in preliminary results: the KMT retained Taipei and 12 of 22 mayoral posts while the DPP rose to nine, winning Taichung; China dispatched 33 warplanes and eight warships around the island.  
  *Sources:* AP, Taiwan Central Election Commission (CEC) via CNA, The True Post (28 Nov 2026 preliminary returns).
- **Briefs Strip:**
  - *Chess:* Gukesh–Sindarov fourth draw, 2–2 (Game 4 in Geneva drawn in 34 moves). *Sources:* Chess.com, ChessBase, Lichess (28 Nov 2026).
  - *Ukraine:* Russia claims a record 1,246 drones downed overnight (unverified claim by Moscow); at least 10 civilians killed in Russian strikes across Ukraine on Saturday. *Sources:* AP, RFE/RL (28 Nov 2026).
- **Footer:**
  - *Gaza:* 1 killed, 5 wounded Saturday as truce violations continue. *Source:* Anadolu Agency (28 Nov 2026).
  - *Pongkor, Indonesia:* Search ends — 13 dead, 14 still missing out of 27 trapped. *Sources:* jawawa.id, detikJabar (28 Nov 2026).

## Usage

```bash
python3 compose.py   # Regenerates entry.png deterministically from assets/
python3 main.py      # Copies entry.png to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png)
```

## Verification

- **Format:** PNG, 1024×1024 RGB
- **Byte size:** 990,051 bytes (< 1 MiB / 1,048,576 bytes)
- **SHA-256:** `704d7aa5cb0cda448abeb1926e185343cd644ef5f0b94b48c02055b90d9ce916`
- **Determinism:** Verified byte-identical across repeated `compose.py` renders and two independent `main.py` runs to separate `MAKEFUN_OUTPUT_DIR` directories.
- **Runtime:** `main.py` uses Python standard library only and makes no external network requests.
