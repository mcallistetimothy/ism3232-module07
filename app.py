# app.py
# Author: Maliyah Timothy

import streamlit as st

from agent import SupportChatbot
from database import (
    all_apps,
    approve_request,
    apps_by_term,
    create_tables,
    reject_request,
    set_app_status,
    waiting_requests,
)
from fallback_model import FallbackModel
from keyword_model import KeywordModel
from ollama_model import OllamaModel
from settings import DB_FILE, INSTRUCTIONS, MODEL_NAME
from tools import AGCTools

COURSE_MODEL = "Course model, keyword rules if it is down"
KEYWORDS_ONLY = "Keyword rules only (no AI)"


def make_model(choice):
    """Return the model selected in the sidebar."""
    if choice == KEYWORDS_ONLY:
        return KeywordModel()
    return FallbackModel(OllamaModel(MODEL_NAME), KeywordModel())


def show(text):
    """Display chat text without treating dollar signs as math."""
    st.markdown(text.replace("$", "\\$"))


create_tables(DB_FILE)
st.title("Ascend Global Caribbean")

choice = st.sidebar.radio("Model", [COURSE_MODEL, KEYWORDS_ONLY])
st.sidebar.caption(
    "If the course model is unavailable, keyword rules answer instead. "
    "Keyword rules can look up applications and programs but cannot file changes."
)

if "bot" not in st.session_state:
    tools = AGCTools(DB_FILE)
    st.session_state.bot = SupportChatbot("Ascend", INSTRUCTIONS, tools, KeywordModel())

bot = st.session_state.bot
bot.model = make_model(choice)

chat_tab, staff_tab = st.tabs(["Chat", "Staff"])

with chat_tab:
    for message in bot.history:
        if message["role"] != "tool":
            with st.chat_message(message["role"]):
                show(message["content"])

    user_message = st.chat_input("Ask about an application or program")
    if user_message:
        with st.spinner("Ascend is thinking..."):
            bot.respond(user_message)
        st.rerun()

with staff_tab:
    if "notice" in st.session_state:
        st.success(st.session_state.notice)
        del st.session_state.notice

    st.subheader("Waiting for approval")
    waiting = waiting_requests(DB_FILE)

    if not waiting:
        st.write("Nothing is waiting.")

    for request in waiting:
        number = request["number"]
        text_col, approve_col, reject_col = st.columns([4, 1, 1])

        text_col.text(
            f"Request {number}: application {request['app_id']} "
            f"intake term to {request['new_value']}"
        )

        if approve_col.button("Approve", key=f"approve{number}"):
            st.session_state.notice = approve_request(DB_FILE, number)
            st.rerun()

        if reject_col.button("Reject", key=f"reject{number}"):
            reject_request(DB_FILE, number)
            st.session_state.notice = f"Request {number} rejected."
            st.rerun()

    st.subheader("Applications")
    applications = all_apps(DB_FILE)
    st.dataframe(applications)

    st.subheader("Applications by intake term")
    st.dataframe(apps_by_term(DB_FILE))

    st.subheader("Edit application status")
    with st.form("edit_status"):
        app_id = st.selectbox(
            "Application",
            [app["app_id"] for app in applications],
        )
        status = st.selectbox(
            "New status",
            ["application received", "payment received", "visa in progress"],
        )

        if st.form_submit_button("Save"):
            set_app_status(DB_FILE, app_id, status)
            st.session_state.notice = (
                f"Application {app_id} status updated to {status}."
            )
            st.rerun()
