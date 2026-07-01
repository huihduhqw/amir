from data.data_processor import process_excel
from analysis.scenario_runner import run_all_scenarios

path = r"TestFiles\چهارگانه صبا .xls"

data = process_excel(path)

results = run_all_scenarios(
    data["debit"],
    data["credit"],
    data["persons"],
    data["summary"],
)

for name, df in results.items():

    print("=" * 60)
    print(name)
    print(df.shape)
    from analysis.scenario_runner import get_available_scenarios

print("=" * 60)
print("Available Scenarios")

for code, title in get_available_scenarios():
    print(code, "-", title)