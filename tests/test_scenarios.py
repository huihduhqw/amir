from data.parquet_manager import load_all
from analysis.scenarios import ScenarioEngine

data = load_all()

engine = ScenarioEngine(
    data["debit"],
    data["credit"],
    data["persons"],
    data["summary"],
)

print("=" * 60)
print("Scenario 1")
print(
    engine.scenario_high_turnover(
        100_000_000
    )
)

print("=" * 60)
print("Scenario 2")
print(
    engine.scenario_missing_person_id()
)

print("=" * 60)
print("Scenario 3")
print(
    engine.scenario_large_transactions(
        50_000_000
    )
)

print("=" * 60)
print("Scenario 4")
print(
    engine.scenario_unknown_bank()
)
print("=" * 60)
print("Scenario 5")
print(engine.scenario_duplicate_transactions())

print("=" * 60)
print("Scenario 6")
print(engine.scenario_frequent_accounts())

print("=" * 60)
print("Scenario 7")
print(engine.scenario_total_amount_per_account())

print("=" * 60)
print("Scenario 8")
print(engine.scenario_missing_account())

print("=" * 60)
print("Scenario 9")
print(engine.scenario_zero_amount())
from data.parquet_manager import load_transactions
from graph.graph_builder import TransactionGraph

graph = TransactionGraph()

graph.add_transactions(
    load_transactions()
)

nx_graph = graph.to_networkx()

print("=" * 60)
print("Scenario 10")
print(
    engine.scenario_money_cycles(
        nx_graph
    )
)

print("=" * 60)
print("Scenario 11")
print(
    engine.scenario_bridge_accounts(
        nx_graph
    )
)

print("=" * 60)
print("Scenario 12")
print(
    engine.scenario_high_degree_accounts(
        nx_graph
    )
)

print("=" * 60)
print("Scenario 13")
print(
    engine.scenario_suspicious_clusters(
        nx_graph
    )
)