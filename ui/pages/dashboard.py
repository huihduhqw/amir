import streamlit as st

from ui.components.metric_card import metric_card
from ui.services.data_service import dashboard_stats


def render_dashboard():

    stats = dashboard_stats()

    st.subheader("🏠 داشبورد")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("اشخاص", stats["persons"], "👤")

    with c2:
        metric_card("تراکنش‌ها", stats["transactions"], "💳", "#16A34A")

    with c3:
        metric_card("جمع واریز", stats["credits"], "📈", "#F59E0B")

    with c4:
        metric_card("جمع برداشت", stats["debits"], "📉", "#DC2626")

    st.divider()

    st.info("سامانه رهجو آماده تحلیل پرونده‌های مالی است.")