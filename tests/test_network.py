from data.parquet_manager import load_transactions
from graph.graph_builder import TransactionGraph
from analysis.network_analyzer import NetworkAnalyzer

df = load_transactions()

g = TransactionGraph()

g.add_transactions(df)

analyzer = NetworkAnalyzer(g.to_networkx())

print("=" * 50)
print("Hub Accounts")
print(analyzer.hub_accounts())

print("=" * 50)
print("Isolated")
print(analyzer.isolated_accounts())

print("=" * 50)
print("Self Loops")
print(analyzer.self_loops())

print("=" * 50)
print("Top In Degree")
print(analyzer.top_in_degree())

print("=" * 50)
print("Top Out Degree")
print(analyzer.top_out_degree())

print("=" * 50)
print("Components")
print(analyzer.weakly_connected_components())