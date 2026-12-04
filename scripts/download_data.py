"""Re-download the bundled dataset and verify it is the same file.

The original dataset URL is dead (the S3 bucket no longer exists), so the
bundled ``data/vgsales.csv`` comes from a public GitHub mirror of the
identical Kaggle dataset. This script re-fetches that mirror and checks
the download against the bundled file (md5) and against the aggregates
recorded in the original June 2020 run.

Run from the repo root:

    python scripts/download_data.py

Exit code 0 means the mirror still serves the verified file.
"""

import hashlib
import sys
from pathlib import Path

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "vgsales.csv"

MIRROR_URL = (
    "https://raw.githubusercontent.com/Aranaur/aranaur.rbind.io/"
    "main/datasets/video_games_sales/vgsales.csv"
)

# md5 of the bundled file, verified 2026-12-04.
EXPECTED_MD5 = "67fa6f5efdc100db4586aa80556e8620"

# Aggregates from the original June 2020 saved outputs (after the same
# dropna + int-Year cleaning the notebook does).
CHECKS = {
    "rows_raw": 16598,
    "null_year": 271,
    "null_publisher": 58,
    "rows_cleaned": 16291,
    "action_global_m": 1722.84,
    "role_playing_jp_m": 350.29,
    "ps2_global_m": 1233.46,
    "nintendo_global_m": 1784.43,
    "year_2008_global_m": 678.90,
}


def md5_of(path: Path) -> str:
    return hashlib.md5(path.read_bytes()).hexdigest()


def check_aggregates(df: pd.DataFrame) -> list[str]:
    problems = []
    if len(df) != CHECKS["rows_raw"]:
        problems.append(f"rows: {len(df)} != {CHECKS['rows_raw']}")
    if int(df["Year"].isnull().sum()) != CHECKS["null_year"]:
        problems.append("Year null count mismatch")
    if int(df["Publisher"].isnull().sum()) != CHECKS["null_publisher"]:
        problems.append("Publisher null count mismatch")
    clean = df.dropna().copy()
    clean["Year"] = clean["Year"].astype(int)
    if len(clean) != CHECKS["rows_cleaned"]:
        problems.append(f"cleaned rows: {len(clean)} != {CHECKS['rows_cleaned']}")
    genre = clean.groupby("Genre")["Global_Sales"].sum()
    jp = clean.groupby("Genre")["JP_Sales"].sum()
    if round(genre["Action"], 2) != CHECKS["action_global_m"]:
        problems.append("Action global total mismatch")
    if round(jp["Role-Playing"], 2) != CHECKS["role_playing_jp_m"]:
        problems.append("Role-Playing Japan total mismatch")
    if round(clean.groupby("Platform")["Global_Sales"].sum()["PS2"], 2) != CHECKS["ps2_global_m"]:
        problems.append("PS2 global total mismatch")
    if round(clean.groupby("Publisher")["Global_Sales"].sum()["Nintendo"], 2) != CHECKS["nintendo_global_m"]:
        problems.append("Nintendo global total mismatch")
    if round(clean.groupby("Year")["Global_Sales"].sum()[2008], 2) != CHECKS["year_2008_global_m"]:
        problems.append("2008 global total mismatch")
    return problems


def main() -> None:
    print(f"fetching {MIRROR_URL}")
    resp = requests.get(MIRROR_URL, timeout=60)
    resp.raise_for_status()
    tmp = DATA.with_suffix(".csv.download")
    tmp.write_bytes(resp.content)
    got_md5 = md5_of(tmp)
    print(f"downloaded md5: {got_md5}")
    if got_md5 != EXPECTED_MD5:
        print(f"MISMATCH: bundled file md5 is {EXPECTED_MD5}")
        print("The mirror's file has changed - do not overwrite the bundled copy blindly.")
        tmp.unlink(missing_ok=True)
        sys.exit(1)
    problems = check_aggregates(pd.read_csv(tmp))
    tmp.unlink(missing_ok=True)
    if problems:
        print("aggregate checks failed:")
        for p in problems:
            print(f"  - {p}")
        sys.exit(1)
    print("OK: mirror file matches the bundled copy (md5 + all aggregate checks).")


if __name__ == "__main__":
    main()
