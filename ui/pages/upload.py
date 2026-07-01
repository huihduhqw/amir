import streamlit as st

from ui.services.header_detector import detect_header
from ui.services.state import set_dataframe


def render_upload():

    st.markdown("## 📂 بارگذاری فایل")
    st.caption("فایل اکسل تراکنش‌های بانکی را انتخاب کنید.")

    uploaded_file = st.file_uploader(
        label="",
        type=["xlsx", "xls"],
        help="Excel Files (.xlsx , .xls)",
    )

    if uploaded_file is None:
        return

    with st.spinner("در حال خواندن فایل ..."):

        try:

            df = detect_header(uploaded_file)

            set_dataframe(df)

        except Exception as e:

            st.error(f"خطا در خواندن فایل:\n{e}")
            return

    st.success("✅ فایل با موفقیت بارگذاری شد.")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "📄 تعداد رکورد",
        f"{len(df):,}",
    )

    c2.metric(
        "📑 تعداد ستون",
        len(df.columns),
    )

    c3.metric(
        "💾 حجم داده",
        f"{df.memory_usage(deep=True).sum()/1024/1024:.2f} MB",
    )

    with st.expander("📋 ستون‌های شناسایی شده", expanded=False):

        st.write(df.columns.tolist())

    st.markdown("### 👀 پیش‌نمایش داده")

    st.dataframe(
        df.head(100),
        use_container_width=True,
        height=500,
    )