# The World in One Day — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b20-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b20-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026** —
50 stories (3 heroes + 10 cards + 27 ALSO + 10 briefs), built for the
[news-image-20261126](https://make.fun/bounty/news-image-20261126) bounty on make.fun.

## Layout V18 — map left, heroes right, cards below

- **Masthead + DATE CHECK:** the day named up front, plus the stories
  deliberately left out because they are *not* 26 November (COP31 failed
  22 Nov, Shenzhou-24 launched 25 Nov, Cairo tanker blast 25 Nov,
  Cartagena hostages freed 25 Nov, Australia–Solomon pact 25 Nov,
  UK energy +26% 25 Nov, Huawei verdict 24 Nov).
- **Top half:** a large world map with 13 numbered pins (left, 55%) next
  to three stacked heroes (right, 45%) — Macy's 100th Thanksgiving parade
  postponed for the first time ever by weather [C], the IRGC claim of two
  tankers hit by mines in the Strait of Hormuz [CL], and the global market
  rebound on Trump's tariff salvo [C]. Each hero carries a full-sentence
  WHY IT MATTERS above its stat bar.
- **Bottom half:** 10 top-story cards (5 × 2), 27 more stories in ALSO,
  10 more briefs, and a sources footer.
- **Tags:** `[C]` confirmed, `[R]` reported, `[CL]` claim — on every
  hero, card, ALSO item and brief.

## How it is built

- `gen.py` (Pillow, build time only) renders `entry.png` at 1024×1024.
  Every string is measured with PIL font metrics and asserted to fit its
  real column width; art is drawn on a layer exactly the size of its own
  box and pasted, so art never covers text.
- `main.py` is standard-library only (`os` + `shutil`): it copies
  `entry.png` to `os.environ["MAKEFUN_OUTPUT_DIR"]` (default `out`).
  The grader runs stdlib-only, so `main.py` imports no Pillow.

## Verification

- `entry.png`: 1024×1024 px, 198050 bytes, under the 1 MiB limit.
- SHA-256: `17db005d93f9cca83810eb480a2cfa9519f4b7352bb74abbb1e7c76a468b2fec`
- Stdlib-venv simulation (27 Nov ~02:26 WIB: fresh venv without Pillow,
  `import PIL` raises ModuleNotFoundError, different cwd, empty output
  dir, read-only repo copy): exit 0, output SHA matches entry.png.
- Duplicate scan (ALSO vs heroes/cards, ALSO vs ALSO, briefs vs
  heroes/cards, ≥3 shared distinctive words): 0 flags.
- Facts checked against Reuters / AP / BBC / CNN / NPR / UKMTO / ONS /
  KCNA reporting of 26 November 2026 (see the bounty canon).
