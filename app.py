import streamlit as st
from datetime import datetime
from bot import ChatBot

st.set_page_config(page_title="Simple Chatbot", page_icon="🤖", layout="centered")

@st.cache_resource
def load_bot():
    return ChatBot(intents_path="intents.json", threshold=0.25)

bot = load_bot()

st.title("🤖 Simple Chatbot")
st.caption("Built with Streamlit. Edit `intents.json` to teach the bot new skills!")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! I'm your chatbot. Ask me anything."}
    ]

# Display chat history
for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.write(m["content"])

# Chat input
prompt = st.chat_input("Type your message...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    # Bot response
    response = bot.reply(prompt)
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.write(response)

with st.expander("ℹ️ How to customize"):
    st.markdown("""
- Open **intents.json** and add your own intents.
- Each intent needs a unique `tag`, some example `patterns`, and `responses`.
- Save and **Refresh** this page to reload changes.
""")

st.sidebar.header("Settings")
st.sidebar.write("No settings yet. You can expose thresholds and toggles here.")
