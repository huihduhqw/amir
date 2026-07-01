import streamlit as st


def render_results(results: dict):

    st.header("نتایج سناریوها")

    if not results:
        st.info("هنوز تحلیلی اجرا نشده است.")
        return

    names = list(results.keys())

    selected = st.selectbox(
        "انتخاب سناریو",
        names,
    )

    df = results[selected]

    st.subheader(selected)

    st.write(f"تعداد رکوردها: {len(df)}")

    try:
        st.dataframe(
            df.to_pandas(),
            width="stretch",
        )
    except Exception:
        st.write(df)