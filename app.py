import json
from pathlib import Path
import streamlit as st
from router import queue

FIXTURES = Path(__file__).parent / "fixtures"
rules = json.loads((FIXTURES / "rules.json").read_text())
st.set_page_config(page_title="Human Handoff", layout="wide")
st.title("Human Handoff")
if "messages" not in st.session_state:
    st.session_state.messages = json.loads((FIXTURES / "messages.json").read_text())
with st.form("new", clear_on_submit=True):
    text = st.text_input("Try a customer message")
    if st.form_submit_button("Route it") and text:
        ids = [m["id"] for m in st.session_state.messages]
        st.session_state.messages.append({"id": max(ids, default=0) + 1, "text": text})

routed = queue(st.session_state.messages, rules)
person, bot = st.columns(2)
person.subheader("Needs a person")
bot.subheader("Bot can handle")
for m in routed:
    with (person if m["to"] == "person" else bot).container(border=True):
        st.write(m["text"])
        if m["reasons"]:
            st.caption(f"Priority {m['priority']} · {', '.join(m['reasons'])}")
            if st.button("Resolved", key=m["id"]):
                st.session_state.messages = [x for x in st.session_state.messages if x["id"] != m["id"]]
                st.rerun()
