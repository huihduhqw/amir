from data.data_processor import process_excel

from analysis.scenario_runner import (
    run_all_scenarios,
)

from analysis.risk_score import (
    calculate_risk_score,
)

from reports.charts import (
    risk_score_chart,
)

path = r"TestFiles\چهارگانه صبا .xls"

data = process_excel(path)

results = run_all_scenarios(
    data["debit"],
    data["credit"],
    data["persons"],
    data["summary"],
)

risk = calculate_risk_score(results)

image = risk_score_chart(risk)

print(image)