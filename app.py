import os
# from dotenv import load_dotenv
import streamlit as st
from src.ui import render_sidebar, render_chat
from src.prompts import DEFAULT_SYSTEM_PROMPT

# load_dotenv()

st.set_page_config(page_title="Streamlit Web Chatbot", page_icon="💬", layout="wide")

if "messages" not in st.session_state:
    st.session_state["messages"] = []
if "system_prompt" not in st.session_state:
    st.session_state["system_prompt"] = os.getenv("SYSTEM_PROMPT", DEFAULT_SYSTEM_PROMPT)
if "model" not in st.session_state:
    st.session_state["model"] = os.getenv("DEFAULT_OPENAI_MODEL", "gpt-4o-mini")
if "temperature" not in st.session_state:
    st.session_state["temperature"] = float(os.getenv("DEFAULT_TEMPERATURE", "0.7"))
if "streaming" not in st.session_state:
    st.session_state["streaming"] = False
if "stop_streaming" not in st.session_state:
    st.session_state["stop_streaming"] = False

render_sidebar()
render_chat()
