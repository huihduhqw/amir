from pathlib import Path
from datetime import datetime

import streamlit as st

from ui.config.theme import THEME


BASE_DIR = Path(__file__).resolve().parent.parent
LOGO = BASE_DIR / "assets" / "logo.png"


def render_header():

    left, right = st.columns([1, 6])

    with left:

        if LOGO.exists():

            st.image(str(LOGO), width=70)

    with right:

        st.title(THEME["APP_NAME"])

        st.caption(THEME["APP_SUBTITLE"])

        st.caption(datetime.now().strftime("%Y-%m-%d %H:%M"))

    st.divider()