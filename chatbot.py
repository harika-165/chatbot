import streamlit as st

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Chatbot",
    page_icon="🤖",
    layout="centered"
)

# ---------- CUSTOM UI (CSS) ----------
st.markdown("""
<style>
body {
    background-color: #343541;
}
.main {
    background-color: #343541;
}
.chat-title {
    text-align: center;
    color: white;
    font-size: 30px;
    font-weight: bold;
    margin-bottom: 10px;
}
.chat-subtitle {
    text-align: center;
    color: #bcbcbc;
    margin-bottom: 20px;
}
</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.markdown("<div class='chat-title'>🤖 Python Chatbot</div>", unsafe_allow_html=True)
st.markdown("<div class='chat-subtitle'>ChatGPT-like Chatbot</div>", unsafe_allow_html=True)

# ---------- CHAT MEMORY ----------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------- CHATBOT LOGIC ----------
def bot_reply(text):
    text = text.lower()

    if "hello" in text or "hi" in text:
        return "Hello 👋 How can I help you?"
    elif "your name" in text:
        return "I am a Python-based chatbot."
    elif "who created you" in text:
        return "I was created as a college project using Python."
    elif "help" in text:
        return "Sure! Ask me anything."
    elif "bye" in text:
        return "Goodbye 😊 Have a nice day!"
    else:
        return "I'm still learning 🤖 Please try another question."

# ---------- DISPLAY CHAT ----------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# ---------- USER INPUT ----------
user_input = st.chat_input("Type your message here...")

if user_input:
    # User message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })
    with st.chat_message("user"):
        st.write(user_input)

    # Bot response
    reply = bot_reply(user_input)
    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })
    with st.chat_message("assistant"):
        st.write(reply)
