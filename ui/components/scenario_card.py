import networkx as nx
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from analysis.visualization import (
    VISUALIZATION,
    bar_data,
    network_data,
    pie_data,
    timeline_data,
)


def render_scenario_card(
    scenario_id,
    result,
):

    config = VISUALIZATION[scenario_id]

    table = result["table"]
    graph = result["graph"]
    stats = result["stats"]

    st.title(
        f'{result["icon"]} {result["title"]}'
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("رکورد", stats["rows"])
    c2.metric("ستون", stats["columns"])
    c3.metric("Null", stats["nulls"])

    if len(table) == 0:

        st.success("مورد مشکوکی یافت نشد.")

        return

    st.divider()

    chart = config["chart"]

    # =====================================================
    # BAR
    # =====================================================

    if chart == "bar":

        data = bar_data(
            table,
            config["x"],
            config["y"],
        )

        if data is not None:

            fig = px.bar(
                data,
                x=config["x"],
                y=config["y"],
                text=config["y"],
                color=config["y"],
            )

            fig.update_layout(
                height=550,
                xaxis_title="",
                yaxis_title="",
                coloraxis_showscale=False,
            )

            st.plotly_chart(
                fig,
                use_container_width=True,
            )

    # =====================================================
    # PIE
    # =====================================================

    elif chart == "pie":

        data = pie_data(
            table,
            config["label"],
            config["value"],
        )

        if data is not None:

            fig = px.pie(
                data,
                names=config["label"],
                values=config["value"],
                hole=.5,
            )

            fig.update_traces(
                textposition="inside",
                textinfo="percent+label",
            )

            fig.update_layout(
                height=550,
            )

            st.plotly_chart(
                fig,
                use_container_width=True,
            )

    # =====================================================
    # GRAPH
    # =====================================================

    elif chart == "graph" and graph is not None:

        pos = nx.spring_layout(
            graph,
            k=0.8,
            seed=42,
        )

        edge_x = []
        edge_y = []

        for s, t in graph.edges():

            x0, y0 = pos[s]
            x1, y1 = pos[t]

            edge_x.extend(
                [x0, x1, None]
            )

            edge_y.extend(
                [y0, y1, None]
            )

        edge_trace = go.Scatter(
            x=edge_x,
            y=edge_y,
            mode="lines",
            hoverinfo="none",
            line=dict(
                width=0.8,
                color="#BBBBBB",
            ),
        )

        node_x = []
        node_y = []
        labels = []
        sizes = []

        for node in graph.nodes():

            x, y = pos[node]

            node_x.append(x)
            node_y.append(y)

            labels.append(node)

            sizes.append(
                max(
                    graph.degree(node) * 4,
                    12,
                )
            )

        node_trace = go.Scatter(

            x=node_x,
            y=node_y,

            mode="markers+text",

            text=labels,

            textposition="top center",

            hovertext=labels,

            hoverinfo="text",

            marker=dict(
                size=sizes,
                color=sizes,
                colorscale="Turbo",
                line=dict(width=1),
                showscale=True,
            ),
        )

        fig = go.Figure(
            [
                edge_trace,
                node_trace,
            ]
        )

        fig.update_layout(

            height=750,

            showlegend=False,

            xaxis=dict(
                visible=False,
            ),

            yaxis=dict(
                visible=False,
            ),

            margin=dict(
                l=5,
                r=5,
                t=5,
                b=5,
            ),

        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    # =====================================================
    # TIMELINE
    # =====================================================

    timeline = timeline_data(table)

    if timeline is not None:

        fig = px.line(
            timeline,
            x="shamsi_date",
            y="count",
            markers=True,
        )

        fig.update_layout(
            height=350,
            xaxis_title="",
            yaxis_title="تعداد",
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    # =====================================================
    # TABLE
    # =====================================================

    st.subheader("جزئیات")

    st.dataframe(
        table.to_pandas(),
        use_container_width=True,
        hide_index=True,
        height=520,
    )