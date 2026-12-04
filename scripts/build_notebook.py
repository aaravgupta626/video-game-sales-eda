"""Build the cleaned notebook ``video_game_sales_eda.ipynb``.

The notebook is written from scratch (new narrative, no lesson boilerplate)
and then executed separately with nbclient so its outputs are real re-run
results, not copied 2020 outputs.

Run from the repo root:

    python scripts/build_notebook.py
    python scripts/run_notebook.py   # executes it in place
"""

from pathlib import Path

import nbformat as nbf

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "video_game_sales_eda.ipynb"


def md(text: str):
    return nbf.v4.new_markdown_cell(text.strip())


def code(text: str):
    return nbf.v4.new_code_cell(text.strip())


def build() -> nbf.NotebookNode:
    nb = nbf.v4.new_notebook()
    nb.metadata = {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.12.3"},
    }

    nb.cells = [
        md("""
# Video Game Sales — Exploratory Data Analysis

An exploratory analysis of 16,598 video games (1980–2020) and the
8,811.97 million units they sold. The question is a market-entry one:
**which games sell, where, on what, and when?** — broken into four parts:

1. How did total units sold grow year by year, in each region and globally?
2. Which genres sell the most — globally, and in Japan specifically?
3. Which publishers sell the most?
4. Which platforms sell the most?

Plus three extensions I added on top of the original analysis: each
region's share of global sales, how concentrated sales are among the top
publishers and platforms, and sales by decade.
"""),
        md("""
## The data

`data/vgsales.csv` — 16,598 games that sold over 100,000 copies each,
scraped from VGChartz and distributed via Kaggle (see `data/README.md`
for provenance and the verification against the original 2020 run).
Sales are in **millions of units**.

| Column | Meaning |
|---|---|
| `Rank` | Rank by global units sold (1 = best-selling) |
| `Name` | Game title |
| `Platform` | Platform the game was released for (Wii, PS2, X360, …) |
| `Year` | Release year |
| `Genre` | Genre (Action, Sports, Role-Playing, …) |
| `Publisher` | Publisher |
| `NA_Sales` | Units sold in North America (millions) |
| `EU_Sales` | Units sold in Europe (millions) |
| `JP_Sales` | Units sold in Japan (millions) |
| `Other_Sales` | Units sold in the rest of the world (millions) |
| `Global_Sales` | Units sold worldwide (millions) |

The best-selling game in the file is Wii Sports (Wii, 2006) at 82.74M units.
"""),
        md("## 1. Load the data"),
        code("""
import matplotlib.pyplot as plt
import pandas as pd

plt.rcParams["figure.figsize"] = (11, 5)

df = pd.read_csv("data/vgsales.csv")
df.head()
"""),
        code("""
df.shape  # (rows, columns)
"""),
        md("""
## 2. Treat the missing values

Only `Year` (271 rows) and `Publisher` (58 rows) have missing values.
I drop those rows — 307 rows in total (22 rows are missing both), 1.9% of
the file — leaving 16,291 games, and cast `Year` to integer. Dropping
rather than imputing is the right call here: a missing release year can't
be guessed, and a missing publisher can't be assigned, and the loss is
small. One consequence to keep in mind: every total below is computed on
the 16,291 cleaned rows, so it is very slightly lower than the total over
the raw file.
"""),
        code("""
df.isnull().sum()
"""),
        code("""
df = df.dropna()
df["Year"] = df["Year"].astype(int)
df.isnull().sum()
"""),
        code("""
df.shape
"""),
        md("""
## 3. Yearly trend — total units sold per year

Grouping by release year and summing each region's sales shows the
market's shape: slow growth through the 1980s and 1990s, a steep climb
from 2001, a peak in 2008, then a decline. Note the tail of the series:
2016 drops to 70.90M and the file has a single 2017 game (0.05M) and one
2020 game (0.29M) — the dataset is a 2016 scrape, so 2016 is a partial
year and the post-2015 fall is at least partly a coverage artefact, not
necessarily a market collapse (see Limitations).
"""),
        code("""
REGIONS = ["NA_Sales", "EU_Sales", "JP_Sales", "Other_Sales"]
COLS = REGIONS + ["Global_Sales"]

yearly = df.groupby("Year")[COLS].sum()
yearly
"""),
        code("""
for col in COLS:
    plt.figure()
    plt.plot(yearly.index, yearly[col], marker="o", ms=3)
    plt.xlabel("Release year")
    plt.ylabel("Units sold (million)")
    plt.title(f"Units sold per year — {col}")
    plt.grid(alpha=0.3)
    plt.show()
"""),
        md("""
**Q: In which year were the most games sold globally, and how many?**

**A: 2008 — 678.90 million units** (351.44M in North America, 184.40M in
Europe, 60.26M in Japan, 82.39M elsewhere). 2008 alone is 7.7% of all
units in the file. 2009 is second at 667.30M.
"""),
        code("""
yearly[yearly["Global_Sales"] == yearly["Global_Sales"].max()]
"""),
        md("""
## 4. Genre — total units sold per genre

Action dominates globally (1,722.84M, 19.6% of all units), followed by
Sports (1,309.24M) and Shooter (1,026.20M). Japan is the exception: it is
the only region where Role-Playing leads, and by a wide margin.
"""),
        code("""
total_genre = df.groupby("Genre")[COLS].sum()
total_genre
"""),
        code("""
top_genre = total_genre.sort_values("Global_Sales", ascending=False).head(10)
top_genre["Global_Sales"].sort_values().plot.barh(color="#4C72B0")
plt.xlabel("Global sales (million units)")
plt.title("Top 10 genres by global sales")
plt.tight_layout()
plt.show()
"""),
        md("""
**Q: Which genre is most popular in Japan, and how many units did it sell there?**

**A: Role-Playing — 350.29 million units in Japan**, 27.3% of all Japanese
sales in the file. The next genre in Japan, Action, sold less than half
that (158.65M). Role-Playing is also the only genre where Japan outsells
North America (350.29M vs 326.50M).
"""),
        code("""
total_genre[total_genre["JP_Sales"] == total_genre["JP_Sales"].max()].index
"""),
        code("""
for col in COLS:
    print(col)
    print(total_genre[col].sort_values(ascending=False), "\\n")
"""),
        md("""
**Q: Which genre sells the most globally, and how much?**

**A: Action — 1,722.84 million units**, ahead of Sports (1,309.24M) and
Shooter (1,026.20M). Action leads in every region except Japan.
"""),
        md("""
## 5. Publisher — total units sold per publisher

576 publishers appear in the file. Nintendo is far ahead of everyone
else; Electronic Arts is second. (Note: in the original 2020 notebook the
two print loops in this section and the next mistakenly re-printed the
*genre* table — the code here prints the publisher and platform tables
it was meant to.)
"""),
        code("""
total_publisher = df.groupby("Publisher")[COLS].sum()
for col in COLS:
    print(col)
    print(total_publisher[col].sort_values(ascending=False).head(10), "\\n")
"""),
        code("""
top_pub = total_publisher.sort_values("Global_Sales", ascending=False).head(10)
top_pub["Global_Sales"].sort_values().plot.barh(color="#4C72B0")
plt.xlabel("Global sales (million units)")
plt.title("Top 10 publishers by global sales")
plt.tight_layout()
plt.show()
"""),
        md("""
**Q: Which publisher sells the most units globally, and how much?**

**A: Nintendo — 1,784.43 million units**, 20.3% of all units in the file —
more than the next two publishers (Electronic Arts, 1,093.39M, and
Activision, 721.41M) combined would suggest at first glance, and over
1.6× Electronic Arts alone. Nintendo's lead is driven by the Wii/DS era
plus its back catalogue (Wii Sports alone is 82.74M).
"""),
        md("""
## 6. Platform — total units sold per platform

31 platforms appear in the file. The PlayStation 2 is the best-selling
platform by a clear margin, and the top 10 platforms account for 76.5%
of all units sold.
"""),
        code("""
platform_sum = df.groupby("Platform")[COLS].sum()
for col in COLS:
    print(col)
    print(platform_sum[col].sort_values(ascending=False).head(10), "\\n")
"""),
        code("""
top_plat = platform_sum.sort_values("Global_Sales", ascending=False).head(10)
top_plat["Global_Sales"].sort_values().plot.barh(color="#4C72B0")
plt.xlabel("Global sales (million units)")
plt.title("Top 10 platforms by global sales")
plt.tight_layout()
plt.show()
"""),
        md("""
**Q: On which platform were the most units sold globally, and how many?**

**A: PlayStation 2 (PS2) — 1,233.46 million units**, ahead of the Xbox 360
(969.60M) and PlayStation 3 (949.35M). The PS2's lead reflects its long
life (2000–2013) and huge installed base; the Wii (909.81M) and DS
(818.91M) round out the top five.
"""),
        md("""
## 7. Extension — regional share

North America is roughly half the market in this file (49.1% of units),
Europe a bit over a quarter (27.3%), Japan 14.6%, and the rest of the
world 9.0%. The regional pattern is not uniform across genres: Japan is
the Role-Playing market, while Shooter is overwhelmingly a
North-America/Europe genre (only 38.18M of its 1,026.20M units sold in
Japan).
"""),
        code("""
regional = df[COLS].sum()
share = pd.DataFrame({
    "Total (M units)": regional[REGIONS],
    "Share of global (%)": (regional[REGIONS] / regional["Global_Sales"] * 100).round(1),
})
share
"""),
        code("""
share["Total (M units)"].plot.bar(color="#4C72B0")
plt.ylabel("Units sold (million)")
plt.title("Total units sold by region")
plt.tight_layout()
plt.show()
"""),
        md("""
## 8. Extension — concentration and the decade trend

**Concentration.** The top 10 publishers take 70.6% of all units and the
top 10 platforms 76.5% — this is a market dominated by a few big names,
with a long tail of 576 publishers and 31 platforms behind them.

**Decades.** The 2000s are the story of this dataset: 4,636.08M units,
52.6% of the total, from 9,183 games — more than the 1980s, 1990s and
2010s combined in unit terms. The 2010s (2,520.11M) look smaller, but
that is partly the coverage artefact noted above: the scrape stops in
2016, so the decade is cut short.
"""),
        code("""
top10_pub_share = top_pub["Global_Sales"].sum() / df["Global_Sales"].sum() * 100
top10_plat_share = top_plat["Global_Sales"].sum() / df["Global_Sales"].sum() * 100
print(f"Top 10 publishers' share of global sales: {top10_pub_share:.1f}%")
print(f"Top 10 platforms' share of global sales: {top10_plat_share:.1f}%")
print(f"Publishers in file: {df['Publisher'].nunique()}, platforms: {df['Platform'].nunique()}")
"""),
        code("""
df_decade = df.copy()
df_decade["Decade"] = (df_decade["Year"] // 10 * 10).astype(str) + "s"
decade = df_decade.groupby("Decade").agg(
    Global_Sales=("Global_Sales", "sum"), Games=("Name", "size")
)
decade["Share of global (%)"] = (decade["Global_Sales"] / decade["Global_Sales"].sum() * 100).round(1)
decade
"""),
        code("""
decade["Global_Sales"].plot.bar(color="#4C72B0")
plt.ylabel("Global sales (million units)")
plt.title("Global video game sales by decade")
plt.tight_layout()
plt.show()
"""),
        md("""
## Conclusions

1. **The market peaked in 2008.** 678.90M units were sold that year —
   7.7% of the entire 1980–2020 file — at the height of the Wii/DS/PS3/
   Xbox 360 generation. Sales rise almost monotonically from 2001 to
   2008, then fall steadily.
2. **Action is the global genre, Role-Playing is Japan's.** Action leads
   worldwide (1,722.84M) and in every region except Japan, where
   Role-Playing dominates (350.29M, 27.3% of Japanese sales) — the clearest
   regional taste difference in the data.
3. **Nintendo and the PS2 are the biggest single names.** Nintendo sold
   1,784.43M units (20.3% of the total, 1.6× its nearest rival) and the
   PlayStation 2 is the top platform at 1,233.46M units.
4. **Sales are concentrated.** The top 10 publishers hold 70.6% of units
   and the top 10 platforms 76.5%; North America alone is 49.1% of the
   market. A market-entry strategy that ignores Nintendo, the big
   Western publishers, and the North American market is ignoring most of
   the demand this dataset records.
5. **The 2000s were the decade.** 52.6% of all units in the file come
   from games released in 2000–2009.
"""),
        md("""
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
- **Cleaning choice.** The 307 rows dropped for missing `Year`/`Publisher`
  (1.9%) mean every total here is marginally below the raw file's total.
  The headline figures (PS2 1,233.46M, Nintendo 1,784.43M, 2008 678.90M,
  Action 1,722.84M, Role-Playing in Japan 350.29M) reproduce the original
  June 2020 run exactly on the verified mirror dataset — see
  `data/README.md`.
- **What I'd do next:** join critic/user scores (e.g. Metacritic) to test
  whether better-reviewed games actually sell more; split the yearly
  trend by platform generation instead of calendar year; and re-run on a
  post-2016 dataset to see whether the 2008 peak still stands.
"""),
    ]
    return nb


if __name__ == "__main__":
    nb = build()
    nbf.write(nb, OUT)
    print(f"wrote {OUT} ({len(nb.cells)} cells)")
