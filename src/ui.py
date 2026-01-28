import os
import streamlit as st
from src.llm import stream_chat
from src.prompts import AVAILABLE_MODELS
from src.utils import has_api_key, format_error


def render_sidebar() -> None:
    with st.sidebar:
        st.header("설정")
        default_model = st.session_state.get("model", os.getenv("DEFAULT_OPENAI_MODEL", "gpt-4o-mini"))
        model = st.selectbox("모델", AVAILABLE_MODELS, index=AVAILABLE_MODELS.index(default_model) if default_model in AVAILABLE_MODELS else 0)
        st.session_state["model"] = model
        temperature = st.slider("Temperature", 0.0, 1.0, float(st.session_state.get("temperature", 0.7)), 0.05)
        st.session_state["temperature"] = temperature
        st.text_area("시스템 프롬프트", value=st.session_state.get("system_prompt", ""), key="system_prompt", height=150)
        if st.button("대화 초기화"):
            st.session_state["messages"] = []
            st.session_state["stop_streaming"] = False


def render_chat() -> None:
    st.title("💬 Streamlit Web Chatbot")
    if not has_api_key():
        st.warning("OPENAI_API_KEY가 설정되어 있지 않습니다. .env 또는 환경변수를 설정하세요.")
    for m in st.session_state.get("messages", []):
        with st.chat_message(m["role"]):
            st.markdown(m["content"])
    user_input = st.chat_input("메시지를 입력하세요")
    if not user_input:
        return
    st.session_state["messages"].append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)
    with st.chat_message("assistant"):
        placeholder = st.empty()
        st.session_state["streaming"] = True
        full_text = ""
        try:
            with st.spinner("응답 생성 중..."):
                api_messages = [{"role": "system", "content": st.session_state.get("system_prompt", "")}] + st.session_state["messages"]
                for piece in stream_chat(api_messages, st.session_state["model"], st.session_state["temperature"]):
                    full_text += piece
                    placeholder.markdown(full_text)
        except Exception as e:
            st.error(format_error(e))
        finally:
            st.session_state["streaming"] = False
        st.session_state["messages"].append({"role": "assistant", "content": full_text or ""})
