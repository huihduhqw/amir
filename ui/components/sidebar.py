import streamlit as st


MENU = {
    "🏠 داشبورد": "dashboard",
    "📂 بارگذاری فایل": "upload",
    "🔍 تحلیل سناریوها": "analysis",
    "🕸️ شبکه تراکنش‌ها": "graph",
    "🤖 گزارش هوشمند": "ai",
    "📄 گزارش‌ها": "reports",
    "⚙️ تنظیمات": "settings",
}


def render_sidebar():

    with st.sidebar:

        st.markdown(
            """
            <div style="text-align:center;padding:10px 0 25px 0;">
                <div style="font-size:58px;">🛡️</div>
                <h2 style="margin-bottom:5px;">RAHJO</h2>
                <p style="font-size:13px;color:#94A3B8;">
                سامانه کشف تقلب مالی
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        page = st.radio(
            "",
            list(MENU.keys()),
            label_visibility="collapsed",
        )

        st.markdown("---")

        st.info("🟢 سامانه آماده تحلیل")

        st.caption("Version 0.1.0")

    return MENU[page]