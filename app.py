import streamlit as st
from bot import ask

st.set_page_config(page_title="Smile Care Assistant", page_icon="🦷")
st.title("🦷 Smile Care Dental Clinic")
st.caption("Ask about timings, fees, doctors and appointments.")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant",
         "content": "Assalam o Alaikum! How can I help you today?"}
    ]

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.write(m["content"])

question = st.chat_input("Type your question here")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer, score = ask(question)
        st.write(answer.strip())
    st.session_state.messages.append(
        {"role": "assistant", "content": answer.strip()}
    )
