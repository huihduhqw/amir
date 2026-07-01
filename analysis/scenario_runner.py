from analysis.scenario_registry import SCENARIOS
from analysis.scenarios import ScenarioEngine
from graph.graph_builder import TransactionGraph


def get_available_scenarios():

    return SCENARIOS


def _build_engine(
    debit,
    credit,
    persons,
    summary,
):

    engine = ScenarioEngine(
        debit,
        credit,
        persons,
        summary,
    )

    builder = TransactionGraph()

    builder.add_transactions(debit)

    graph = builder.to_networkx()

    return engine, graph


def run_scenario(
    scenario_id,
    debit,
    credit,
    persons,
    summary,
):

    engine, graph = _build_engine(
        debit,
        credit,
        persons,
        summary,
    )

    scenario_map = {

        "scenario_01":
            lambda: engine.scenario_high_turnover(
                100_000_000
            ),

        "scenario_02":
            engine.scenario_missing_person_id,

        "scenario_03":
            lambda: engine.scenario_large_transactions(
                100_000_000
            ),

        "scenario_04":
            engine.scenario_unknown_bank,

        "scenario_05":
            engine.scenario_duplicate_transactions,

        "scenario_06":
            engine.scenario_frequent_accounts,

        "scenario_07":
            engine.scenario_total_amount_per_account,

        "scenario_08":
            engine.scenario_missing_account,

        "scenario_09":
            engine.scenario_zero_amount,

        "scenario_10":
            lambda: engine.scenario_money_cycles(
                graph
            ),

        "scenario_11":
            lambda: engine.scenario_bridge_accounts(
                graph
            ),

        "scenario_12":
            lambda: engine.scenario_high_degree_accounts(
                graph
            ),

        "scenario_13":
            lambda: engine.scenario_suspicious_clusters(
                graph
            ),

    }

    if scenario_id not in scenario_map:

        raise ValueError(
            f"Scenario '{scenario_id}' not found."
        )

    result = scenario_map[scenario_id]()

    return {

    "id": scenario_id,

    "title": next(
        s["title"]
        for s in SCENARIOS
        if s["id"] == scenario_id
    ),

    "icon": next(
        s["icon"]
        for s in SCENARIOS
        if s["id"] == scenario_id
    ),

    "table": result,

    "graph": graph,

    "row_count": len(result),

    "column_count": len(result.columns),

}