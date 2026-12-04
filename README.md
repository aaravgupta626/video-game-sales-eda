# Video Game Sales — Exploratory Data Analysis

An exploratory analysis of 16,598 video games released between 1980 and
2020 and the 8,811.97 million units they sold: which games sell, where,
on what, and when — plus how concentrated the market is and how sales
moved by decade.

## The question

Imagine a company considering entering the video game business, by
building games and platforms or by funding developers. Before investing,
it needs to know: are there enough buyers, are buyer numbers growing,
what kinds of games sell best, and which platforms do people actually
play on? This analysis answers that with sales data, in four parts plus
three extensions:

1. **Yearly trend** — total units sold per year, by region and globally.
2. **Genre** — which genres sell the most, globally and in Japan.
3. **Publisher** — which publishers sell the most.
4. **Platform** — which platforms sell the most.
5. *(Extension)* **Regional share** — how the global total splits across
   North America, Europe, Japan, and the rest of the world.
6. *(Extension)* **Concentration** — the top 10 publishers' and
   platforms' shares of all units sold.
7. *(Extension)* **Decade trend** — sales by decade.

## The data

`data/vgsales.csv` — 16,598 games that sold over 100,000 copies each,
scraped from VGChartz and distributed via Kaggle. Columns: `Rank`,
`Name`, `Platform`, `Year`, `Genre`, `Publisher`, `NA_Sales`,
`EU_Sales`, `JP_Sales`, `Other_Sales`, `Global_Sales` (sales in millions
of units). The best-selling game in the file is Wii Sports (Wii, 2006)
at 82.74M units.

**Provenance note:** the original analysis loaded this file from a
course-provider S3 URL. That bucket no longer exists (verified
2026-12-04: S3 returns `NoSuchBucket`, HTTP 404), so the file bundled
here comes from a public GitHub mirror of the identical Kaggle dataset.
Identity was verified against the original June 2020 saved outputs
before use — the mirror reproduces every saved number exactly (see
`data/README.md` for the check table, and `scripts/download_data.py`
to re-verify the mirror). No data was fabricated.

## Method

- **Cleaning.** Only `Year` (271 rows) and `Publisher` (58 rows) have
  missing values. Those rows are dropped — 307 rows total, 1.9% of the
  file — leaving **16,291 games**, and `Year` is cast to integer.
  Dropping is the right call here: a missing release year can't be
  guessed and a missing publisher can't be assigned. Every total below
  is computed on the cleaned 16,291 rows.
- **Aggregation.** `groupby` + `sum` of the five sales columns by year,
  genre, publisher, and platform; the extension tables are shares of the
  cleaned global total (8,811.97M) and a decade grouping of `Year`.
- **Charts.** Line plots for the yearly trend; bar charts for the
  categorical breakdowns (genre, publisher, platform, region, decade).

## Results (verified by actual re-run, 2026-12-04)

The notebook was re-executed end to end in the shared environment
(Python 3.12, pandas 3.1.2) — 38 cells, 0 errors — and `src/analysis.py`
reproduces the same numbers and plots. **Every headline number matches
the original June 2020 saved outputs exactly.**

### Yearly trend

Sales grow slowly through the 1980s–90s, climb steeply from 2001, peak
in **2008 at 678.90M units** (351.44M North America, 184.40M Europe,
60.26M Japan, 82.39M elsewhere) — 7.7% of all units in the file — then
fall. 2009 is second at 667.30M.

![Yearly sales by region](plots/yearly_sales_by_region.png)

### Genre

| Genre | Global (M) | North America | Europe | Japan | Rest of world |
|---|---:|---:|---:|---:|---:|
| Action | 1,722.84 | 861.77 | 516.48 | 158.65 | 184.92 |
| Sports | 1,309.24 | 670.09 | 371.34 | 134.76 | 132.65 |
| Shooter | 1,026.20 | 575.16 | 310.45 | 38.18 | 101.90 |
| Role-Playing | 923.83 | 326.50 | 187.57 | 350.29 | 59.38 |
| Platform | 829.13 | 445.99 | 200.65 | 130.65 | 51.51 |
| Misc | 789.87 | 396.92 | 211.77 | 106.67 | 73.92 |
| Racing | 726.76 | 356.93 | 236.31 | 56.61 | 76.68 |
| Fighting | 444.05 | 220.74 | 100.00 | 87.15 | 36.19 |
| Simulation | 389.98 | 181.78 | 113.02 | 63.54 | 31.36 |
| Puzzle | 242.21 | 122.01 | 50.52 | 56.68 | 12.47 |

**Action is the top genre globally (1,722.84M, 19.6% of all units)** and
leads in every region except Japan. **In Japan, Role-Playing leads by a
wide margin — 350.29M units, 27.3% of all Japanese sales** — more than
double the next genre there (Action, 158.65M), and the only genre where
Japan outsells North America.

![Top 10 genres](plots/genre_top10_global.png)

### Publisher

| Publisher | Global (M) |
|---|---:|
| Nintendo | 1,784.43 |
| Electronic Arts | 1,093.39 |
| Activision | 721.41 |
| Sony Computer Entertainment | 607.28 |
| Ubisoft | 473.54 |
| Take-Two Interactive | 399.30 |
| THQ | 340.44 |
| Konami Digital Entertainment | 278.56 |
| Sega | 270.70 |
| Namco Bandai Games | 253.65 |

**Nintendo is the top publisher at 1,784.43M units — 20.3% of the total**,
1.6× its nearest rival (Electronic Arts). 576 publishers appear in the
file, but the top 10 take **70.6%** of all units sold.

![Top 10 publishers](plots/publisher_top10_global.png)

### Platform

| Platform | Global (M) |
|---|---:|
| PS2 | 1,233.46 |
| X360 | 969.60 |
| PS3 | 949.35 |
| Wii | 909.81 |
| DS | 818.91 |
| PS | 727.39 |
| GBA | 305.62 |
| PSP | 291.71 |
| PS4 | 278.10 |
| PC | 254.70 |

**The PlayStation 2 is the top platform at 1,233.46M units**, ahead of
the Xbox 360 (969.60M) and PlayStation 3 (949.35M). The top 10 platforms
take **76.5%** of all units (31 platforms in the file).

![Top 10 platforms](plots/platform_top10_global.png)

### Regional share and decade trend

| Region | Units (M) | Share of global |
|---|---:|---:|
| North America | 4,327.65 | 49.1% |
| Europe | 2,406.69 | 27.3% |
| Japan | 1,284.27 | 14.6% |
| Rest of world | 788.91 | 9.0% |

| Decade | Global sales (M) | Games | Share |
|---|---:|---:|---:|
| 1980s | 376.58 | 205 | 4.3% |
| 1990s | 1,278.91 | 1,769 | 14.5% |
| 2000s | 4,636.08 | 9,183 | 52.6% |
| 2010s | 2,520.11 | 5,133 | 28.6% |
| 2020s | 0.29 | 1 | 0.0% |

The 2000s alone account for **52.6% of all units in the file**.

![Regional share](plots/regional_share.png)

![Decade sales](plots/decade_sales.png)

## Conclusions

1. **The market peaked in 2008.** 678.90M units that year — 7.7% of the
   entire file — at the height of the Wii/DS/PS3/Xbox 360 generation.
   Sales rise almost monotonically from 2001 to 2008, then fall steadily.
2. **Action is the global genre, Role-Playing is Japan's.** Action leads
   worldwide (1,722.84M) and in every region except Japan, where
   Role-Playing dominates (350.29M) — the clearest regional taste
   difference in the data.
3. **Nintendo and the PS2 are the biggest single names.** Nintendo sold
   1,784.43M units (20.3% of the total) and the PlayStation 2 is the top
   platform at 1,233.46M units.
4. **Sales are concentrated.** The top 10 publishers hold 70.6% of units
   and the top 10 platforms 76.5%; North America alone is 49.1% of the
   market. A market-entry strategy that ignores Nintendo, the big Western
   publishers, and North America is ignoring most of the demand this
   dataset records.
5. **The 2000s were the decade.** 52.6% of all units in the file come
   from games released in 2000–2009.

## How to run

```bash
pip install -r requirements.txt
python -m src.analysis          # regenerates plots/ and results/summary.json
python scripts/run_notebook.py  # re-executes video_game_sales_eda.ipynb in place
python scripts/download_data.py # re-verifies the bundled data against its mirror
```

Repo layout:

```
├── video_game_sales_eda.ipynb   # cleaned notebook (38 cells, executed, 0 errors)
├── src/analysis.py              # the same analysis as a reusable module
├── scripts/
│   ├── build_notebook.py        # builds the notebook from scratch
│   ├── run_notebook.py          # executes the notebook in place (fails on any error)
│   └── download_data.py         # re-verifies data/vgsales.csv against its mirror
├── data/
│   ├── vgsales.csv              # bundled dataset (16,598 rows; md5 in data/README.md)
│   └── README.md                # provenance + verification table
├── plots/                       # 6 charts regenerated by src/analysis.py
└── results/summary.json         # key numbers from the re-run
```

## What was fixed vs. the original notebook

- **Publisher/platform tables were never actually printed.** The
  original code's print loops in those two sections mistakenly re-printed
  the *genre* table (`total_genre[i]` instead of `total_publisher[i]` /
  `platform_sum[i]`). The cleaned notebook prints the correct tables;
  the original Q&A answers (Nintendo 1,784.43M, PS2 1,233.46M) check out
  against them.
- **Charts.** The original drew line plots over categorical labels
  (genre, publisher, platform); the cleaned version uses bar charts for
  categorical breakdowns and keeps line plots for the yearly trend.
- **Modern pandas.** The old `groupby(...).agg(func={...})` call is
  replaced with the current API; the notebook runs cleanly on pandas 3.
- **Narrative rewritten** as a standalone write-up (question, data,
  method, findings, conclusions). All lesson boilerplate — instructions,
  "things to do", submission steps, Colab links, image links — removed.
- **Conclusions section added** (the original had none), plus the three
  extensions (regional share, concentration, decade trend) and a
  limitations section.

## Limitations — read before quoting these numbers

- **The data is a 2016 scrape, not a complete market record.** It covers
  games that sold over 100,000 copies, as tracked by VGChartz. Smaller
  games, digital-only sales, and post-2016 releases are absent; 2016
  itself is a partial year (70.90M vs 264.44M in 2015), and the single
  2017 and 2020 rows are stragglers. The post-2015 decline in the yearly
  chart is therefore partly a data-coverage effect.
- **Sales are VGChartz estimates**, not audited publisher figures, and
  `Global_Sales` is the sum of the four regional estimates.
- **Units, not revenue.** A 2008 Wii Sports bundle counts the same as a
  full-price 2015 release; nothing here says anything about profitability.
- **Cleaning choice.** The 307 dropped rows (1.9%) mean every total here
  is marginally below the raw file's total.

## What I'd do next

- Join critic/user scores (e.g. Metacritic) to test whether
  better-reviewed games actually sell more.
- Split the yearly trend by platform generation instead of calendar year.
- Re-run on a post-2016 dataset to see whether the 2008 peak still stands.
