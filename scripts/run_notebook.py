"""Execute ``video_game_sales_eda.ipynb`` in place with nbclient.

Run from the repo root (so the notebook's relative ``data/vgsales.csv``
path resolves):

    python scripts/run_notebook.py

Fails loudly if any cell errors, so a clean exit means a clean re-run.
"""

from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parent.parent
NB = ROOT / "video_game_sales_eda.ipynb"


def main() -> None:
    nb = nbformat.read(NB, as_version=4)
    client = NotebookClient(nb, timeout=300, kernel_name="python3",
                            resources={"metadata": {"path": str(ROOT)}})
    client.execute()
    errors = [
        (i, o.get("ename"), o.get("evalue"))
        for i, c in enumerate(nb.cells)
        for o in c.get("outputs", [])
        if o.get("output_type") == "error"
    ]
    nbformat.write(nb, NB)
    if errors:
        raise SystemExit(f"FAILED - {len(errors)} erroring cell(s): {errors}")
    print(f"executed {NB} cleanly: {len(nb.cells)} cells, 0 errors")


if __name__ == "__main__":
    main()
