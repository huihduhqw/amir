import polars as pl

from analysis.risk_score import calculate_risk_score


def build_summary_sheet(
    scenario_results: dict[str, pl.DataFrame],
) -> pl.DataFrame:
    """
    ساخت شیت خلاصه گزارش
    """

    risk = calculate_risk_score(
        scenario_results
    )

    rows = []

    total_score = (
        risk
        .filter(pl.col("scenario") == "TOTAL")
        .item(-1, "score")
    )

    rows.append(
        {
            "عنوان": "تعداد سناریوها",
            "مقدار": len(scenario_results),
        }
    )

    rows.append(
        {
            "عنوان": "سناریوهای دارای هشدار",
            "مقدار": sum(
                df.height > 0
                for df in scenario_results.values()
            ),
        }
    )

    rows.append(
        {
            "عنوان": "امتیاز ریسک کل",
            "مقدار": total_score,
        }
    )

    return pl.DataFrame(rows)