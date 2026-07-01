from pathlib import Path

import matplotlib.pyplot as plt
import polars as pl


def risk_score_chart(
    risk_df: pl.DataFrame,
    output_dir: str = "exports/charts",
):
    """
    نمودار امتیاز ریسک سناریوها
    """

    Path(output_dir).mkdir(
        parents=True,
        exist_ok=True,
    )

    df = risk_df.filter(
        pl.col("scenario") != "TOTAL"
    )

    x = df["scenario"].to_list()
    y = df["score"].to_list()

    plt.figure(figsize=(10, 5))

    plt.bar(x, y)

    plt.xticks(rotation=45)

    plt.tight_layout()

    path = Path(output_dir) / "risk_score.png"

    plt.savefig(path)

    plt.close()

    return str(path)