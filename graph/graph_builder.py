from collections import defaultdict

import polars as pl
import networkx as nx


class TransactionGraph:

    def __init__(self):

        self.graph = nx.DiGraph()

    # -----------------------------------------------------

    def add_transactions(
        self,
        df: pl.DataFrame,
    ):

        self.graph.clear()

        required = [
            "customer_account_no",
            "beneficiary_account_no",
            "transaction_amount",
        ]

        for col in required:

            if col not in df.columns:
                raise ValueError(f"{col} وجود ندارد.")

        for row in df.to_dicts():

            src = row["customer_account_no"]
            dst = row["beneficiary_account_no"]

            if src is None or dst is None:
                continue

            src = str(src).strip()
            dst = str(dst).strip()

            if src == "" or dst == "":
                continue

            amount = row.get("transaction_amount", 0)

            try:
                amount = float(amount)
            except Exception:
                amount = 0

            if self.graph.has_edge(src, dst):

                self.graph[src][dst]["weight"] += amount
                self.graph[src][dst]["count"] += 1

            else:

                self.graph.add_edge(

                    src,
                    dst,

                    weight=amount,

                    count=1,

                )

    # -----------------------------------------------------

    def number_of_nodes(self):

        return self.graph.number_of_nodes()

    def number_of_edges(self):

        return self.graph.number_of_edges()

    # -----------------------------------------------------

    def degree_table(self):

        rows = []

        for node in self.graph.nodes():

            rows.append({

                "account": node,

                "degree": self.graph.degree(node),

                "in_degree": self.graph.in_degree(node),

                "out_degree": self.graph.out_degree(node),

            })

        return pl.DataFrame(rows)

    # -----------------------------------------------------

    def transaction_sum(self):

        total = defaultdict(float)

        for src, _, data in self.graph.edges(data=True):

            total[src] += data["weight"]

        return pl.DataFrame({

            "account": list(total.keys()),

            "amount": list(total.values()),

        })

    # -----------------------------------------------------

    def graph_data(self):

        pos = nx.spring_layout(

            self.graph,

            seed=7,

            k=0.6,

        )

        nodes = []

        for node in self.graph.nodes():

            nodes.append({

                "id": node,

                "label": node,

                "degree": self.graph.degree(node),

                "x": float(pos[node][0]),

                "y": float(pos[node][1]),

            })

        edges = []

        for s, t, data in self.graph.edges(data=True):

            edges.append({

                "source": s,

                "target": t,

                "weight": data["weight"],

                "count": data["count"],

            })

        return {

            "nodes": nodes,

            "edges": edges,

        }

    # -----------------------------------------------------

    def to_networkx(self):

        return self.graph