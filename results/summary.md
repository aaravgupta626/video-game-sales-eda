# Results - verified by re-run, 2026-12-04

Computed by `python -m src.analysis` on the bundled `data/vgsales.csv`
(16,598 rows → 16,291 after dropping the 307 rows missing `Year` or
`Publisher`). The full per-row tables are in the executed notebook.

## Headline numbers

| Question | Answer |
|---|---|
| Total units sold (cleaned rows) | **8,811.97M** |
| Peak year, globally | **2008 - 678.90M** (7.7% of the total) |
| Top genre, globally | **Action - 1,722.84M** (19.6%) |
| Top genre, Japan | **Role-Playing - 350.29M** (27.3% of Japanese sales) |
| Top publisher | **Nintendo - 1,784.43M** (20.3%) |
| Top platform | **PS2 - 1,233.46M** |

## Extensions (computed in this re-run)

| Measure | Value |
|---|---|
| Regional share | North America 49.1%, Europe 27.3%, Japan 14.6%, rest of world 9.0% |
| Top-10 publishers' share | 70.6% (576 publishers in file) |
| Top-10 platforms' share | 76.5% (31 platforms in file) |
| Sales by decade | 1980s 376.58M (4.3%), 1990s 1,278.91M (14.5%), 2000s 4,636.08M (52.6%), 2010s 2,520.11M (28.6%), 2020s 0.29M |

## Comparison with the original June 2020 run

Every headline number above **matches the original saved outputs
exactly** (Action 1,722.84M; Role-Playing in Japan 350.29M; PS2
1,233.46M; Nintendo 1,784.43M; 2008 678.90M) - the bundled mirror file
is the same dataset. See `data/README.md` for the full check table.

Two things differ from the original notebook, both fixed deliberately:

1. **Publisher and platform tables.** The original code's print loops in
   sections 5 and 6 mistakenly re-printed the *genre* table
   (`total_genre[i]` instead of `total_publisher[i]` /
   `platform_sum[i]`), so the publisher and platform breakdowns were
   never actually shown - only the Q&A answers (Nintendo 1,784.43M,
   PS2 1,233.46M) were stated. The cleaned notebook prints the correct
   tables; the Q&A answers check out against them.
2. **Genre/platform/publisher charts.** The original drew line plots
   over categorical labels; the cleaned notebook uses bar charts for
   categorical breakdowns and keeps line plots for the yearly trend.
