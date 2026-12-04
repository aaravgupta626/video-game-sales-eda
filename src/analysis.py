"""Video game sales EDA — reusable analysis.

Loads the bundled ``data/vgsales.csv`` (16,598 games, VGChartz scrape via
Kaggle), cleans it the same way the notebook does, computes the genre /
publisher / platform / yearly aggregates plus the extension tables
(regional share, publisher concentration, decade trend), and writes the
plots used by the README and notebook to ``plots/``.

Run from the repo root:

    python -m src.analysis

Requires: pandas, numpy, matplotlib (see requirements.txt).
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "vgsales.csv"
PLOTS = ROOT / "plots"
RESULTS = ROOT / "results"

REGIONS = ["NA_Sales", "EU_Sales", "JP_Sales", "Other_Sales"]
REGION_LABELS = {
    "NA_Sales": "North America",
    "EU_Sales": "Europe",
    "JP_Sales": "Japan",
    "Other_Sales": "Rest of world",
    "Global_Sales": "Global",
}


def load_raw(path: Path = DATA) -> pd.DataFrame:
    """Load the bundled CSV (16,598 rows, 11 columns)."""
    return pd.read_csv(path)


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Drop rows missing Year or Publisher (307 rows, 1.9%) and cast Year
    to int. Regional/global sales have no missing values."""
    df = df.dropna().copy()
    df["Year"] = df["Year"].astype(int)
    return df


def aggregate(df: pd.DataFrame, by: str) -> pd.DataFrame:
    """Regional + global sales summed per value of ``by``."""
    cols = REGIONS + ["Global_Sales"]
    return df.groupby(by)[cols].sum()


def top_n(table: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """Top ``n`` rows by global sales, descending."""
    return table.sort_values("Global_Sales", ascending=False).head(n)


def regional_share(df: pd.DataFrame) -> pd.DataFrame:
    """Each region's total and share of global sales."""
    totals = df[REGIONS + ["Global_Sales"]].sum()
    out = pd.DataFrame({"Total (M units)": totals[REGIONS]})
    out["Share of global (%)"] = (out["Total (M units)"] / totals["Global_Sales"] * 100).round(1)
    out.index = [REGION_LABELS[c] for c in out.index]
    return out


def decade_sales(df: pd.DataFrame) -> pd.DataFrame:
    """Global sales and game counts per decade."""
    d = df.copy()
    d["Decade"] = (d["Year"] // 10 * 10).astype(str) + "s"
    out = d.groupby("Decade").agg(
        Global_Sales=("Global_Sales", "sum"), Games=("Name", "size")
    )
    out["Share of global (%)"] = (out["Global_Sales"] / out["Global_Sales"].sum() * 100).round(1)
    return out.round(2)


def _barh_top10(table: pd.DataFrame, title: str, path: Path) -> None:
    """Horizontal bar chart of the top 10 by global sales."""
    t10 = top_n(table).sort_values("Global_Sales")
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.barh(t10.index, t10["Global_Sales"], color="#4C72B0")
    ax.set_xlabel("Global sales (million units)")
    ax.set_title(title)
    for i, v in enumerate(t10["Global_Sales"]):
        ax.text(v + 25, i, f"{v:,.2f}", va="center", fontsize=9)
    ax.set_xlim(0, t10["Global_Sales"].max() * 1.18)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def make_plots(df: pd.DataFrame) -> dict[str, Path]:
    """Generate all plots; returns {name: path}."""
    PLOTS.mkdir(parents=True, exist_ok=True)
    made = {}

    yearly = aggregate(df, "Year")
    fig, ax = plt.subplots(figsize=(11, 5))
    for col in REGIONS + ["Global_Sales"]:
        ax.plot(yearly.index, yearly[col], marker="o", ms=3, label=REGION_LABELS[col])
    ax.set_xlabel("Release year")
    ax.set_ylabel("Units sold (million)")
    ax.set_title("Video game units sold per year, by region (1980–2020)")
    ax.legend(ncol=3, fontsize=9)
    ax.grid(alpha=0.3)
    fig.tight_layout()
    p = PLOTS / "yearly_sales_by_region.png"
    fig.savefig(p, dpi=150)
    plt.close(fig)
    made["yearly"] = p

    genre = aggregate(df, "Genre")
    _barh_top10(genre, "Top 10 genres by global sales", PLOTS / "genre_top10_global.png")
    made["genre"] = PLOTS / "genre_top10_global.png"

    publisher = aggregate(df, "Publisher")
    _barh_top10(publisher, "Top 10 publishers by global sales", PLOTS / "publisher_top10_global.png")
    made["publisher"] = PLOTS / "publisher_top10_global.png"

    platform = aggregate(df, "Platform")
    _barh_top10(platform, "Top 10 platforms by global sales", PLOTS / "platform_top10_global.png")
    made["platform"] = PLOTS / "platform_top10_global.png"

    share = regional_share(df)
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.bar(share.index, share["Total (M units)"], color="#4C72B0")
    ax.set_ylabel("Units sold (million)")
    ax.set_title("Total units sold by region (1980–2020)")
    for i, (v, s) in enumerate(zip(share["Total (M units)"], share["Share of global (%)"])):
        ax.text(i, v + 90, f"{v:,.2f}M\n({s}%)", ha="center", fontsize=9)
    ax.set_ylim(0, share["Total (M units)"].max() * 1.2)
    fig.tight_layout()
    p = PLOTS / "regional_share.png"
    fig.savefig(p, dpi=150)
    plt.close(fig)
    made["regional_share"] = p

    dec = decade_sales(df)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(dec.index, dec["Global_Sales"], color="#4C72B0")
    ax.set_ylabel("Global sales (million units)")
    ax.set_title("Global video game sales by decade")
    for i, (v, s) in enumerate(zip(dec["Global_Sales"], dec["Share of global (%)"])):
        ax.text(i, v + 90, f"{v:,.2f}M ({s}%)", ha="center", fontsize=9)
    ax.set_ylim(0, dec["Global_Sales"].max() * 1.18)
    fig.tight_layout()
    p = PLOTS / "decade_sales.png"
    fig.savefig(p, dpi=150)
    plt.close(fig)
    made["decade"] = p

    return made


def summary(df: pd.DataFrame) -> dict:
    """Key numbers for the README / results file."""
    total = float(df["Global_Sales"].sum())
    genre = aggregate(df, "Genre")
    publisher = aggregate(df, "Publisher")
    platform = aggregate(df, "Platform")
    yearly = aggregate(df, "Year")
    peak_year = int(yearly["Global_Sales"].idxmax())
    return {
        "rows_raw": 16598,
        "rows_cleaned": int(len(df)),
        "rows_dropped": 16598 - int(len(df)),
        "year_range": [int(df["Year"].min()), int(df["Year"].max())],
        "total_global_sales_m": round(total, 2),
        "peak_year": peak_year,
        "peak_year_global_sales_m": round(float(yearly.loc[peak_year, "Global_Sales"]), 2),
        "top_genre_global": genre["Global_Sales"].idxmax(),
        "top_genre_global_sales_m": round(float(genre["Global_Sales"].max()), 2),
        "top_genre_japan": genre["JP_Sales"].idxmax(),
        "top_genre_japan_sales_m": round(float(genre["JP_Sales"].max()), 2),
        "top_publisher": publisher["Global_Sales"].idxmax(),
        "top_publisher_sales_m": round(float(publisher["Global_Sales"].max()), 2),
        "top_platform": platform["Global_Sales"].idxmax(),
        "top_platform_sales_m": round(float(platform["Global_Sales"].max()), 2),
        "regional_share_pct": {
            REGION_LABELS[c]: round(float(df[c].sum() / total * 100), 1) for c in REGIONS
        },
        "top10_publisher_share_pct": round(
            float(top_n(publisher)["Global_Sales"].sum() / total * 100), 1
        ),
        "top10_platform_share_pct": round(
            float(top_n(platform)["Global_Sales"].sum() / total * 100), 1
        ),
    }


def main() -> None:
    raw = load_raw()
    df = clean(raw)
    made = make_plots(df)
    s = summary(df)
    RESULTS.mkdir(parents=True, exist_ok=True)
    import json

    (RESULTS / "summary.json").write_text(json.dumps(s, indent=2) + "\n")
    print(f"rows: {len(raw)} raw -> {len(df)} cleaned")
    print(f"total global sales: {s['total_global_sales_m']:,.2f}M units")
    print(f"peak year: {s['peak_year']} ({s['peak_year_global_sales_m']:,.2f}M)")
    print(f"top genre (global): {s['top_genre_global']} ({s['top_genre_global_sales_m']:,.2f}M)")
    print(f"top genre (Japan): {s['top_genre_japan']} ({s['top_genre_japan_sales_m']:,.2f}M)")
    print(f"top publisher: {s['top_publisher']} ({s['top_publisher_sales_m']:,.2f}M)")
    print(f"top platform: {s['top_platform']} ({s['top_platform_sales_m']:,.2f}M)")
    for name, path in made.items():
        print(f"plot: {name} -> {path}")


if __name__ == "__main__":
    main()
