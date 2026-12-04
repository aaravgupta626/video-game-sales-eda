# Data

`vgsales.csv` — 16,598 video games that sold over 100,000 copies each,
with regional and global unit sales (millions), 1980–2020.

| Column | Meaning |
|---|---|
| `Rank` | Rank by global units sold (1 = best-selling) |
| `Name` | Game title |
| `Platform` | Platform the game was released for |
| `Year` | Release year (271 missing) |
| `Genre` | Genre |
| `Publisher` | Publisher (58 missing) |
| `NA_Sales` | Units sold in North America (millions) |
| `EU_Sales` | Units sold in Europe (millions) |
| `JP_Sales` | Units sold in Japan (millions) |
| `Other_Sales` | Units sold in the rest of the world (millions) |
| `Global_Sales` | Units sold worldwide (millions) |

After dropping the 307 rows missing `Year` or `Publisher`, 16,291 rows
remain — the rows every number in this repo is computed from.

## Provenance

The dataset is the well-known "Video Game Sales" dataset (Kaggle:
*videogamesales*), a scrape of VGChartz.com. The original analysis
loaded it from a course-provider S3 URL; that bucket no longer exists
(verified 2026-12-04: S3 returns `NoSuchBucket`, HTTP 404), so the file
bundled here was obtained from a public GitHub mirror of the identical
dataset:

`https://raw.githubusercontent.com/Aranaur/aranaur.rbind.io/main/datasets/video_games_sales/vgsales.csv`

## Verification (2026-12-04)

Identity was verified against the original notebook's saved outputs
(June 2020) *before* use — the mirror reproduces them exactly:

| Check | Mirror (after the notebook's cleaning) | Original saved output |
|---|---|---|
| Rows / columns | 16,598 / 11 | 16,598 (first rows match: Wii Sports, 82.74M) |
| Missing `Year` / `Publisher` | 271 / 58 | 271 / 58 |
| Rows after `dropna()` | 16,291 | 16,291 (implied by the saved tables) |
| Action, global sales | 1,722.84M | 1,722.84M |
| Role-Playing, Japan sales | 350.29M | 350.29M |
| PS2, global sales | 1,233.46M | 1,233.46M |
| Nintendo, global sales | 1,784.43M | 1,784.43M |
| 2008, global sales | 678.90M | 678.90M |

md5 of the bundled file: `67fa6f5efdc100db4586aa80556e8620`

`scripts/download_data.py` re-fetches the mirror and re-runs all of
these checks; it exits non-zero if the mirror's file ever changes.

## Caveats

- The data is a **2016 VGChartz scrape**: games that sold under 100,000
  copies are excluded, 2016 is a partial year (70.90M units vs 264.44M
  in 2015), and the file contains one stray 2017 game and one 2020 game.
- Sales are VGChartz **estimates**, not audited publisher figures.
- Figures are **units sold**, not revenue.
