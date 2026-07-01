import streamlit as st

from ui.services.state import (
    get_dataframe,
    get_selected_scenario,
    set_selected_scenario,
    clear_selected_scenario,
    set_scenario_result,
    get_scenario_result,
)

from ui.services.preprocessor import preprocess

from analysis.ai_recommender import recommend_scenarios
from analysis.scenario_runner import run_scenario
from analysis.scenario_registry import SCENARIOS

from ui.components.scenario_card import render_scenario_card


def risk_color(level):

    return {
        "LOW": "#2ecc71",
        "MEDIUM": "#f39c12",
        "HIGH": "#e74c3c",
        "CRITICAL": "#8e44ad",
    }.get(level, "#3498db")


def render_analysis():

    df = get_dataframe()

    if df is None:

        st.warning("ابتدا فایل اکسل را بارگذاری کنید.")

        return

    current = get_selected_scenario()

    if current:

        col1, col2 = st.columns([1,8])

        with col1:

            if st.button("⬅"):

                clear_selected_scenario()

                st.rerun()

        with col2:

            st.title("نتیجه تحلیل سناریو")

        render_scenario_card(
            current,
            get_scenario_result(),
        )

        return

    ai = recommend_scenarios(df)

    risk = ai.get("risk_level","LOW")

    st.title("🛡 سامانه هوشمند کشف تقلب")

    st.caption("AML Fraud Detection Dashboard")

    st.divider()

    c1,c2,c3,c4 = st.columns(4)

    c1.metric(
        "تعداد تراکنش",
        f"{len(df):,}"
    )

    c2.metric(
        "سناریو",
        len(SCENARIOS)
    )

    c3.metric(
        "پیشنهاد AI",
        len(ai["recommended"])
    )

    c4.markdown(
        f"""
<div style="
background:{risk_color(risk)};
padding:20px;
border-radius:12px;
text-align:center;
color:white;
font-size:22px;
font-weight:bold;
">
{risk}
</div>
""",
        unsafe_allow_html=True,
    )

    st.divider()

    st.subheader("🎯 سناریوهای کشف تقلب")

    cols = st.columns(2)

    for i,item in enumerate(SCENARIOS):

        with cols[i%2]:

            st.markdown(f"""
<div style="
border:1px solid #DDD;
padding:18px;
border-radius:14px;
margin-bottom:10px;
">

<h4>{item['icon']} {item['title']}</h4>

<b>Risk :</b> {item['risk'].upper()}

</div>
""",
unsafe_allow_html=True)

            if st.button(
                "مشاهده تحلیل",
                key=item["id"],
                use_container_width=True,
            ):

                with st.spinner("در حال تحلیل..."):

                    debit,credit,persons,summary = preprocess(df)

                    result = run_scenario(
                        item["id"],
                        debit,
                        credit,
                        persons,
                        summary,
                    )

                set_selected_scenario(item["id"])

                set_scenario_result(result)

                st.rerun()