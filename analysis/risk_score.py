import polars as pl


SCENARIO_WEIGHTS = {
    "scenario_01": 10,
    "scenario_02": 7,
    "scenario_03": 10,
    "scenario_04": 5,
    "scenario_05": 8,
    "scenario_06": 6,
    "scenario_07": 4,
    "scenario_08": 6,
    "scenario_09": 3,
    "scenario_10": 10,
    "scenario_11": 9,
    "scenario_12": 8,
    "scenario_13": 10,
}


def calculate_risk_score(
    scenario_results: dict[str, pl.DataFrame],
) -> pl.DataFrame:

    rows = []

    total = 0

    for scenario, df in scenario_results.items():

        count = df.height

        weight = SCENARIO_WEIGHTS.get(
            scenario,
            1,
        )

        score = count * weight

        total += score

        rows.append(
            {
                "scenario": scenario,
                "count": count,
                "weight": weight,
                "score": score,
            }
        )

    rows.append(
        {
            "scenario": "TOTAL",
            "count": None,
            "weight": None,
            "score": total,
        }
    )

    return pl.DataFrame(rows)