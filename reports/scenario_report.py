import polars as pl

from reports.excel_report import export_excel
from reports.summary_sheet import build_summary_sheet


def export_scenario_report(
    scenario_results: dict[str, pl.DataFrame],
    output_path: str = "scenario_report.xlsx",
):
    """
    خروجی کامل گزارش اکسل
    """

    tables = {}

    tables["Summary"] = build_summary_sheet(
        scenario_results
    )

    for name, df in scenario_results.items():
        tables[name] = df

    export_excel(
        tables,
        output_path,
    )