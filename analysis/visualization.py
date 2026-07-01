import polars as pl
import networkx as nx


# ---------------------------------------------------------
# KPI
# ---------------------------------------------------------

def scenario_kpis(df: pl.DataFrame):

    return {

        "rows": len(df),

        "columns": len(df.columns),

        "nulls": (
            int(df.null_count().sum_horizontal().item())
            if len(df) > 0
            else 0
        ),

    }


# ---------------------------------------------------------
# BAR
# ---------------------------------------------------------

def bar_data(df, x, y):

    if len(df) == 0:
        return None

    if x not in df.columns:
        return None

    if y not in df.columns:
        return None

    return (
        df
        .select([x, y])
        .to_pandas()
    )


# ---------------------------------------------------------
# PIE
# ---------------------------------------------------------

def pie_data(df, label, value):

    if len(df) == 0:
        return None

    if label not in df.columns:
        return None

    if value not in df.columns:
        return None

    return (
        df
        .select([label, value])
        .to_pandas()
    )


# ---------------------------------------------------------
# TIMELINE
# ---------------------------------------------------------

def timeline_data(
    df,
    date_column="shamsi_date",
):

    if len(df) == 0:
        return None

    if date_column not in df.columns:
        return None

    return (
        df
        .group_by(date_column)
        .len()
        .sort(date_column)
        .rename({"len": "count"})
        .to_pandas()
    )


# ---------------------------------------------------------
# NETWORK
# ---------------------------------------------------------

def network_data(graph: nx.Graph):

    return {

        "nodes": [

            {

                "id": node,

                "degree": graph.degree(node),

            }

            for node in graph.nodes()

        ],

        "edges": [

            {

                "source": s,

                "target": t,

            }

            for s, t in graph.edges()

        ],

    }


# ---------------------------------------------------------
# CONFIG
# ---------------------------------------------------------

VISUALIZATION = {

    "scenario_01": {
        "title": "گردش مالی غیرعادی",
        "chart": "bar",
        "x": "person_id",
        "y": "turnover",
    },

    "scenario_02": {
        "title": "اشخاص فاقد کد ملی",
        "chart": "table",
    },

    "scenario_03": {
        "title": "تراکنش‌های بزرگ",
        "chart": "bar",
        "x": "beneficiary_account_no",
        "y": "transaction_amount",
    },

    "scenario_04": {
        "title": "بانک مقصد نامشخص",
        "chart": "pie",
        "label": "beneficiary_bank_name",
        "value": "transaction_amount",
    },

    "scenario_05": {
        "title": "تراکنش‌های تکراری",
        "chart": "table",
    },

    "scenario_06": {
        "title": "حساب‌های پرتراکنش",
        "chart": "bar",
        "x": "beneficiary_account_no",
        "y": "transaction_count",
    },

    "scenario_07": {
        "title": "مجموع تراکنش هر حساب",
        "chart": "bar",
        "x": "beneficiary_account_no",
        "y": "transaction_amount",
    },

    "scenario_08": {
        "title": "حساب مقصد خالی",
        "chart": "table",
    },

    "scenario_09": {
        "title": "تراکنش صفر",
        "chart": "table",
    },

    "scenario_10": {
        "title": "چرخه انتقال پول",
        "chart": "graph",
    },

    "scenario_11": {
        "title": "حساب‌های واسطه",
        "chart": "graph",
    },

    "scenario_12": {
        "title": "حساب‌های بسیار متصل",
        "chart": "graph",
    },

    "scenario_13": {
        "title": "خوشه‌های مشکوک",
        "chart": "graph",
    },

}