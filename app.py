import streamlit as st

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
h1 {
    color: #35e0ae;
}
</style>
""", unsafe_allow_html=True)

st.title("🤖 ANZ AI")
st.caption("Your AI. Your Platform. Your Future.")

st.sidebar.title("ANZ AI")
st.sidebar.button("＋ New Chat")

st.markdown("### Welcome to ANZ AI")
st.write("Your personal AI assistant.")

st.info("AI Engine: Coming soon")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("Ask ANZ AI anything...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        st.write("ANZ AI is being built. AI engine will be connected soon.")

    st.session_state.messages.append({
        "role": "assistant",
        "content": "ANZ AI is being built. AI engine will be connected soon."
    })
