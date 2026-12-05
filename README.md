# Sum Up 4 December 2026's World News in One Image

A newspaper-front-page image summarising the world news of **Friday,
4 December 2026**, built for the make.fun bounty
["Sum up 4 December's world news in one image"](https://make.fun/bounty/news-image-20261204).

The image is a 1024×1024 PNG drawn programmatically with Python PIL
(no AI image generation, so every word stays crisp and legible):
a masthead, one lead story, and six further stories in a two-column grid.

## What's in the image

1. **TOP STORY — RUSSIA:** Blast kills five at Russia's main nuclear arms
   centre. An explosion at the Russian Federal Nuclear Centre in Sarov killed
   five staff; officials said radiation levels were normal and there was no
   threat to the public.
2. **EUROPE:** Kremlin reads out "fake" transcript of Macron–Burnham call.
   Moscow circulated a bogus transcript of a purported call between France's
   Emmanuel Macron and Britain's PM Andy Burnham; London and Paris denounced
   it as fake as Russia summoned envoys.
3. **ECONOMY:** US economy unexpectedly sheds 6,000 jobs in November.
   Payrolls fell 6,000, far short of the 90,000 gain expected; unemployment
   still dipped to 4.0%, its lowest in almost two years.
4. **TECHNOLOGY:** Nvidia chief Jensen Huang grilled by US senators. The
   Nvidia CEO faced a bruising, bipartisan Senate hearing on AI-chip security
   risks, as Washington weighs tighter controls on advanced chips.
5. **ASIA:** Kim Jong-un wraps first state visit to China. North Korea's
   leader ended a Dec 1–3 state visit — 21-gun salute, two meetings with Xi
   Jinping — balancing Beijing against Moscow.
6. **LATIN AMERICA:** Venezuela's González returns after two years in exile.
   Opposition figure Edmundo González, widely recognised as the election
   winner, flew home and was embraced by María Corina Machado.
7. **CLIMATE:** UN: strongest El Niño on record to persist into next year.
   The UN warned the strongest El Niño ever recorded will continue well into
   2027, prolonging heat, drought and flood risks worldwide.

## Sources (all reporting dated 4 December 2026)

- Associated Press — blast at Russia's nuclear arms research centre;
  fake Macron–Burnham transcript; González's return
- Reuters — US November jobs report
- The Wall Street Journal — US jobs report, expectations vs. outcome
- South China Morning Post — Huang Senate hearing; UN El Niño warning;
  González's return
- Yonhap News Agency — Kim Jong-un's state visit to China
- Korea JoongAng Daily — Kim's visit as a Beijing–Moscow balancing act

Every headline and fact on the image was checked against published
reporting from 4 December 2026; nothing was invented.

## How to run

```bash
python3 main.py
# writes /output/entry.png
```

`main.py` uses only the Python 3.13 standard library, makes no network
calls, and simply copies the bundled `entry.png` byte-for-byte to
`/output/entry.png`, so repeated runs produce byte-identical output.

## Files

- `entry.png` — the 1024×1024 image (PNG, ~160 KB)
- `main.py` — deterministic entry program (stdlib only, no network)
- `README.md` — this file
- `LICENSE` — MIT
- `build-log.md` — build notes (Chinese)
