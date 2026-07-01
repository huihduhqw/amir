import streamlit as st

from ui.config.theme import THEME


def render_footer():

    st.divider()

    left, right = st.columns([3, 1])

    with left:
        st.caption(
            f"© {THEME['APP_NAME']} | سامانه هوشمند تحلیل تراکنش‌های مالی"
        )

    with right:
        st.caption(f"Version {THEME['VERSION']}")