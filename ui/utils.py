from pathlib import Path

import streamlit as st


BASE_DIR = Path(__file__).resolve().parent

CSS_FILE = BASE_DIR / "assets" / "css" / "style.css"


def load_css():

    if CSS_FILE.exists():

        with open(CSS_FILE, encoding="utf-8") as f:

            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True,
            )