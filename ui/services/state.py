import streamlit as st


def init_state():

    defaults = {

        # فایل خام
        "dataframe": None,

        # فایل پالایش شده
        "clean_dataframe": None,

        # نتیجه AI
        "ai_result": None,

        # پیشنهادهای AI
        "recommended_scenarios": [],

        # سناریوی فعال
        "selected_scenario": None,

        # نتیجه همان سناریو
        "scenario_result": None,

        # شخص انتخابی
        "selected_person": None,

    }

    for key, value in defaults.items():

        if key not in st.session_state:

            st.session_state[key] = value


# -------------------------------
# DataFrame
# -------------------------------

def set_dataframe(df):
    st.session_state["dataframe"] = df


def get_dataframe():
    return st.session_state["dataframe"]


# -------------------------------
# Clean Data
# -------------------------------

def set_clean_dataframe(df):
    st.session_state["clean_dataframe"] = df


def get_clean_dataframe():
    return st.session_state["clean_dataframe"]


# -------------------------------
# AI
# -------------------------------

def set_ai_result(result):
    st.session_state["ai_result"] = result


def get_ai_result():
    return st.session_state["ai_result"]


# -------------------------------
# Recommended
# -------------------------------

def set_recommended_scenarios(items):
    st.session_state["recommended_scenarios"] = items


def get_recommended_scenarios():
    return st.session_state["recommended_scenarios"]


# -------------------------------
# Active Scenario
# -------------------------------

def set_selected_scenario(scenario):
    st.session_state["selected_scenario"] = scenario


def get_selected_scenario():
    return st.session_state["selected_scenario"]


# -------------------------------
# Scenario Result
# -------------------------------

def set_scenario_result(result):
    st.session_state["scenario_result"] = result


def get_scenario_result():
    return st.session_state["scenario_result"]


# -------------------------------
# Reset
# -------------------------------

def clear_selected_scenario():

    st.session_state["selected_scenario"] = None

    st.session_state["scenario_result"] = None