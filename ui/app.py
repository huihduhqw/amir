from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent

if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st

from ui.config.theme import THEME
from ui.utils import load_css

from ui.components.header import render_header
from ui.components.footer import render_footer

from ui.pages.upload import render_upload
from ui.pages.analysis import render_analysis

from ui.services.state import (
    init_state,
    get_dataframe,
)

# -----------------------------------------------------

st.set_page_config(
    page_title=THEME["APP_NAME"],
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

load_css()

init_state()

# -----------------------------------------------------
# Header
# -----------------------------------------------------

render_header()

st.markdown(
    """
# 🛡 AML Fraud Detection Platform

سامانه هوشمند کشف تقلب و تحلیل تراکنش‌های مالی
"""
)

st.divider()

# -----------------------------------------------------
# Upload Section
# -----------------------------------------------------

upload_container = st.container(border=True)

with upload_container:

    st.subheader("📂 بارگذاری فایل")

    render_upload()

df = get_dataframe()

# -----------------------------------------------------
# Analysis Section
# -----------------------------------------------------

if df is not None:

    st.markdown("<br>", unsafe_allow_html=True)

    analysis_container = st.container(border=True)

    with analysis_container:

        render_analysis()

# -----------------------------------------------------
# Footer
# -----------------------------------------------------

st.divider()

render_footer()