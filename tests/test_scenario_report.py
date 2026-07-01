from data.data_processor import process_excel

from analysis.scenario_runner import (
    run_all_scenarios,
)

from reports.scenario_report import (
    export_scenario_report,
)

path = r"TestFiles\چهارگانه صبا .xls"

data = process_excel(path)

results = run_all_scenarios(
    data["debit"],
    data["credit"],
    data["persons"],
    data["summary"],
)

export_scenario_report(
    results,
    "scenario_report.xlsx",
)

print("Done")