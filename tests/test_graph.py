from data.parquet_manager import load_transactions
from graph.graph_builder import TransactionGraph

df = load_transactions()

graph = TransactionGraph()

graph.add_transactions(df)

print()

print(graph.number_of_nodes())

print(graph.number_of_edges())

print()

print(graph.degree_table())

print()

print(graph.transaction_sum())