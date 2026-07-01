import streamlit as st


def metric_card(
    title: str,
    value,
    icon: str,
    color: str = "#2563EB",
):

    with st.container(border=True):

        col1, col2 = st.columns([1, 4])

        with col1:
            st.markdown(
                f"""
                <div style="
                    width:60px;
                    height:60px;
                    border-radius:12px;
                    background:{color};
                    display:flex;
                    align-items:center;
                    justify-content:center;
                    font-size:28px;
                ">
                    {icon}
                </div>
                """,
                unsafe_allow_html=True,
            )

        with col2:
            st.caption(title)
            st.metric(" ", value, label_visibility="collapsed")