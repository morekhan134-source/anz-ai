
import streamlit as st
from engine import chat_with_anz, check_engine

st.set_page_config(
    page_title="ANZ AI",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #080c14;
    color: white;
}
section[data-testid="stSidebar"] {
    background: #111927;
}
h1, h2, h3, p, label {
    color: white !important;
}
.stChatMessage {
    background: #111927;
    border-radius: 14px;
}
textarea {
    background: #111927 !important;
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

st.title("🤖 ANZ AI")
st.caption("Your AI. Your World.")

with st.sidebar:
    st.title("ANZ AI")
    st.write("Personal AI Assistant")
    if st.button("＋ New Chat"):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.write("Features")
    st.write("💬 AI Chat")
    st.write("✍️ AI Writer")
    st.write("💻 Coding Assistant")
    st.write("📄 File Reader")
    st.write("🎬 Script to Video")
    st.divider()
    st.caption("ANZ AI Studio")

if "messages" not in st.session_state:
    st.session_state.messages = []

try:
    engine_status = check_engine()
    st.caption("Engine status: " + str(engine_status))
except Exception:
    st.warning("AI Engine abhi connect nahi hai.")

if not st.session_state.messages:
    st.markdown("### Welcome to ANZ AI")
    st.write("Aaj main aapki kya help kar sakta hoon?")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("ANZ AI se kuch bhi poochho...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("ANZ AI soch raha hai..."):
            try:
                answer = chat_with_anz(
                    st.session_state.messages
                )
            except Exception as e:
                answer = (
                    "AI Engine connect nahi ho paaya. "
                    "Engine hosting setup karna baaki hai."
                )

            st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
