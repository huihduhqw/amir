from data.data_processor import process_excel
from analysis.scenario_runner import run_all_scenarios
from ai.ai_report import generate_ai_report

path = r"TestFiles\چهارگانه صبا .xls"

data = process_excel(path)

results = run_all_scenarios(
    data["debit"],
    data["credit"],
    data["persons"],
    data["summary"],
)

print(generate_ai_report(results))