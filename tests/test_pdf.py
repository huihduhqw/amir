from data.data_processor import process_excel

from analysis.scenario_runner import (
    run_all_scenarios,
)

from reports.summary_sheet import (
    build_summary_sheet,
)

from reports.pdf_report import (
    export_pdf,
)

path = r"TestFiles\چهارگانه صبا .xls"

data = process_excel(path)

results = run_all_scenarios(
    data["debit"],
    data["credit"],
    data["persons"],
    data["summary"],
)

summary = build_summary_sheet(
    results,
)

export_pdf(
    summary,
    "summary.pdf",
)