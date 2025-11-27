import streamlit as st
import ollama

st.set_page_config(page_title="Local AI - Mistral", page_icon="🤖", layout="centered")

st.title("🤖 Personal Local AI Chatbot")
st.write("Powered by **Ollama")

# Maintain chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.text_input("Ask something:", placeholder="Type your question here...")

if st.button("Send"):
    if user_input.strip():
        # Save user message
        st.session_state.chat_history.append(("You", user_input))

        # Generate reply using your local model
        response = ollama.generate(
            model="mistral",
            prompt=user_input
        )

        reply = response["response"]

        # Save bot reply
        st.session_state.chat_history.append(("AI", reply))

# Display chat
for sender, message in st.session_state.chat_history:
    if sender == "You":
        st.markdown(f"🧑 **You:** {message}")
    else:
        st.markdown(f"🤖 **AI:** {message}")
