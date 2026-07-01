import polars as pl
import networkx as nx


class NetworkAnalyzer:

    def __init__(self, graph: nx.MultiDiGraph):

        self.graph = graph

    def isolated_accounts(self) -> pl.DataFrame:
        """
        حساب‌هایی که فقط یک ارتباط دارند
        """

        data = []

        for node in self.graph.nodes():

            degree = self.graph.degree(node)

            if degree == 1:

                data.append(
                    {
                        "account": node,
                        "degree": degree,
                    }
                )

        return pl.DataFrame(data)

    def hub_accounts(
        self,
        min_degree: int = 5,
    ) -> pl.DataFrame:
        """
        حساب‌های پرتراکنش
        """

        data = []

        for node in self.graph.nodes():

            degree = self.graph.degree(node)

            if degree >= min_degree:

                data.append(
                    {
                        "account": node,
                        "degree": degree,
                        "in_degree": self.graph.in_degree(node),
                        "out_degree": self.graph.out_degree(node),
                    }
                )

        return (
            pl.DataFrame(data)
            .sort("degree", descending=True)
        )

    def self_loops(self) -> pl.DataFrame:
        """
        انتقال به خود
        """

        rows = []

        for u, v, edge in self.graph.edges(data=True):

            if u == v:

                rows.append(
                    {
                        "account": u,
                        "amount": edge.get("amount"),
                        "date": edge.get("date"),
                    }
                )

        return pl.DataFrame(rows)

    def weakly_connected_components(self) -> pl.DataFrame:
        """
        گروه‌های مرتبط
        """

        rows = []

        for idx, component in enumerate(
            nx.weakly_connected_components(self.graph),
            start=1,
        ):

            for account in component:

                rows.append(
                    {
                        "component": idx,
                        "account": account,
                    }
                )

        return pl.DataFrame(rows)

    def top_in_degree(
        self,
        n: int = 20,
    ) -> pl.DataFrame:

        rows = []

        for node in self.graph.nodes():

            rows.append(
                {
                    "account": node,
                    "in_degree": self.graph.in_degree(node),
                }
            )

        return (
            pl.DataFrame(rows)
            .sort("in_degree", descending=True)
            .head(n)
        )

    def top_out_degree(
        self,
        n: int = 20,
    ) -> pl.DataFrame:

        rows = []

        for node in self.graph.nodes():

            rows.append(
                {
                    "account": node,
                    "out_degree": self.graph.out_degree(node),
                }
            )

        return (
            pl.DataFrame(rows)
            .sort("out_degree", descending=True)
            .head(n)
        )