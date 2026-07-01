import polars as pl
import networkx as nx


def _empty(schema: dict) -> pl.DataFrame:
    return pl.DataFrame(schema=schema)


class ScenarioEngine:

    def __init__(
        self,
        debit: pl.DataFrame,
        credit: pl.DataFrame,
        persons: pl.DataFrame,
        summary: pl.DataFrame,
    ):
        self.debit = debit
        self.credit = credit
        self.persons = persons
        self.summary = summary

    # ----------------------------------------------------
    # Scenario 1
    # ----------------------------------------------------

    def scenario_high_turnover(
        self,
        threshold: int,
    ) -> pl.DataFrame:

        return (
            self.summary
            .with_columns(
                (
                    pl.col("total_credits")
                    + pl.col("total_debits")
                ).alias("turnover")
            )
            .filter(
                pl.col("turnover") >= threshold
            )
            .sort(
                "turnover",
                descending=True,
            )
            .head(20)
        )

    # ----------------------------------------------------
    # Scenario 2
    # ----------------------------------------------------

    def scenario_missing_person_id(self) -> pl.DataFrame:

        return self.summary.filter(
            pl.col("person_id").is_null()
            |
            (pl.col("person_id") == "")
        )

    # ----------------------------------------------------
    # Scenario 3
    # ----------------------------------------------------

    def scenario_large_transactions(
        self,
        threshold: int,
    ) -> pl.DataFrame:

        return (
            self.debit
            .filter(
                pl.col("transaction_amount") >= threshold
            )
            .sort(
                "transaction_amount",
                descending=True,
            )
            .head(20)
        )

    # ----------------------------------------------------
    # Scenario 4
    # ----------------------------------------------------

    def scenario_unknown_bank(self) -> pl.DataFrame:

        return self.debit.filter(
            pl.col("beneficiary_bank_name") == "نامشخص"
        )

    # ----------------------------------------------------
    # Scenario 5
    # ----------------------------------------------------

    def scenario_duplicate_transactions(self) -> pl.DataFrame:

        return (
            self.debit
            .group_by(
                [
                    "beneficiary_account_no",
                    "transaction_amount",
                    "shamsi_date",
                ]
            )
            .len()
            .filter(
                pl.col("len") > 1
            )
            .sort(
                "len",
                descending=True,
            )
            .head(20)
        )

    # ----------------------------------------------------
    # Scenario 6
    # ----------------------------------------------------

    def scenario_frequent_accounts(
        self,
        minimum: int = 20,
    ) -> pl.DataFrame:

        return (
            self.debit
            .group_by(
                "beneficiary_account_no"
            )
            .len()
            .rename(
                {"len": "transaction_count"}
            )
            .filter(
                pl.col("transaction_count") >= minimum
            )
            .sort(
                "transaction_count",
                descending=True,
            )
            .head(20)
        )

    # ----------------------------------------------------
    # Scenario 7
    # ----------------------------------------------------

    def scenario_total_amount_per_account(
        self,
    ) -> pl.DataFrame:

        return (
            self.debit
            .group_by(
                "beneficiary_account_no"
            )
            .agg(
                pl.col("transaction_amount").sum()
            )
            .sort(
                "transaction_amount",
                descending=True,
            )
            .head(20)
        )

    # ----------------------------------------------------
    # Scenario 8
    # ----------------------------------------------------

    def scenario_missing_account(self) -> pl.DataFrame:

        return self.debit.filter(
            pl.col("beneficiary_account_no").is_null()
            |
            (pl.col("beneficiary_account_no") == "")
        )

    # ----------------------------------------------------
    # Scenario 9
    # ----------------------------------------------------

    def scenario_zero_amount(self) -> pl.DataFrame:

        return self.debit.filter(
            pl.col("transaction_amount") == 0
        )

    # ----------------------------------------------------
    # Scenario 10
    # ----------------------------------------------------

    def scenario_money_cycles(
        self,
        graph,
        max_cycle_length: int = 6,
    ) -> pl.DataFrame:

        rows = []

        try:

            for cycle in nx.simple_cycles(graph):

                if len(cycle) <= max_cycle_length:

                    rows.append(
                        {
                            "cycle_length": len(cycle),
                            "path": " → ".join(cycle),
                        }
                    )

        except Exception:
            pass

        if not rows:

            return _empty(
                {
                    "cycle_length": pl.Int64,
                    "path": pl.String,
                }
            )

        return (
            pl.DataFrame(rows)
            .sort(
                "cycle_length",
                descending=True,
            )
            .head(20)
        )

    # ----------------------------------------------------
    # Scenario 11
    # ----------------------------------------------------

    def scenario_bridge_accounts(
        self,
        graph,
        threshold: float = 0.05,
    ) -> pl.DataFrame:

        score = nx.betweenness_centrality(graph)

        rows = []

        for account, value in score.items():

            if value >= threshold:

                rows.append(
                    {
                        "account": account,
                        "betweenness": value,
                    }
                )

        if not rows:

            return _empty(
                {
                    "account": pl.String,
                    "betweenness": pl.Float64,
                }
            )

        return (
            pl.DataFrame(rows)
            .sort(
                "betweenness",
                descending=True,
            )
            .head(20)
        )

    # ----------------------------------------------------
    # Scenario 12
    # ----------------------------------------------------

    def scenario_high_degree_accounts(
        self,
        graph,
        minimum_degree: int = 5,
    ) -> pl.DataFrame:

        rows = []

        for node in graph.nodes():

            degree = graph.degree(node)

            if degree >= minimum_degree:

                rows.append(
                    {
                        "account": node,
                        "degree": degree,
                    }
                )

        if not rows:

            return _empty(
                {
                    "account": pl.String,
                    "degree": pl.Int64,
                }
            )

        return (
            pl.DataFrame(rows)
            .sort(
                "degree",
                descending=True,
            )
            .head(20)
        )

    # ----------------------------------------------------
    # Scenario 13
    # ----------------------------------------------------

    def scenario_suspicious_clusters(
        self,
        graph,
    ) -> pl.DataFrame:

        rows = []

        for idx, component in enumerate(
            nx.weakly_connected_components(graph),
            start=1,
        ):

            if len(component) <= 1:
                continue

            for account in component:

                rows.append(
                    {
                        "cluster": idx,
                        "account": account,
                        "cluster_size": len(component),
                    }
                )

        if not rows:

            return _empty(
                {
                    "cluster": pl.Int64,
                    "account": pl.String,
                    "cluster_size": pl.Int64,
                }
            )

        return (
            pl.DataFrame(rows)
            .sort(
                "cluster_size",
                descending=True,
            )
            .head(20)
        )