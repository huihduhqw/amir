import polars as pl


def generate_ai_report(
    scenario_results: dict[str, pl.DataFrame],
) -> str:
    """
    تولید خلاصه هوشمند نتایج
    """

    lines = []

    total = 0

    alerts = 0

    lines.append("گزارش هوشمند تحلیل")
    lines.append("=" * 40)

    for scenario, df in scenario_results.items():

        count = df.height

        total += count

        if count > 0:
            alerts += 1

        lines.append(
            f"{scenario}: {count} مورد"
        )

    lines.append("")
    lines.append(f"تعداد سناریوها: {len(scenario_results)}")
    lines.append(f"سناریوهای دارای هشدار: {alerts}")
    lines.append(f"مجموع موارد شناسایی شده: {total}")

    if alerts == 0:

        level = "ریسک پایین"

    elif alerts <= 3:

        level = "ریسک متوسط"

    elif alerts <= 7:

        level = "ریسک بالا"

    else:

        level = "ریسک بسیار بالا"

    lines.append("")
    lines.append(f"ارزیابی نهایی: {level}")

    return "\n".join(lines)