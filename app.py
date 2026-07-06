import streamlit as st
import os
import sys
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# Add project root to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from models.llm import get_chatgroq_model


# =========================
# 🔹 Get Chat Response
# =========================
def get_chat_response(chat_model, messages, system_prompt):
    try:
        formatted_messages = [SystemMessage(content=system_prompt)]

        # Add conversation history
        for msg in messages:
            if msg["role"] == "user":
                formatted_messages.append(HumanMessage(content=msg["content"]))
            else:
                formatted_messages.append(AIMessage(content=msg["content"]))

        # Get response
        response = chat_model.invoke(formatted_messages)
        return response.content

    except Exception as e:
        return f"❌ Error: {str(e)}"


# =========================
# 🔹 Instructions Page
# =========================
def instructions_page():
    st.title("📘 The Chatbot Blueprint")

    st.markdown("""
## 🔧 Setup Instructions

### 1. Install Dependencies
pip install -r requirements.txt

### 2. Create `.env` file in project folder
GROQ_API_KEY=your_api_key_here

### 3. Run the App
streamlit run app.py

---

## 🚀 Features
- AI Chat using Groq
- Clean UI
- Fast responses
- Session-based memory

---

## ⚠️ Troubleshooting
- Make sure `.env` file exists
- API key should be valid
- Restart app after changes
""")


# =========================
# 🔹 Chat Page
# =========================
def chat_page():
    st.title("🤖 AI ChatBot")

    # Load model safely
    try:
        chat_model = get_chatgroq_model()
    except Exception as e:
        st.error(f"❌ Model Error: {str(e)}")
        st.stop()

    system_prompt = "You are a helpful AI assistant."

    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display previous messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    prompt = st.chat_input("Type your message here...")

    if prompt:
        # Save user message
        st.session_state.messages.append({"role": "user", "content": prompt})

        # Show user message
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = get_chat_response(
                    chat_model,
                    st.session_state.messages,
                    system_prompt
                )
                st.markdown(response)

        # Save bot response
        st.session_state.messages.append({"role": "assistant", "content": response})


# =========================
# 🔹 Main Function
# =========================
def main():
    st.set_page_config(
        page_title="AI ChatBot",
        page_icon="🤖",
        layout="wide"
    )

    # Sidebar
    with st.sidebar:
        st.title("📂 Navigation")

        page = st.radio("Go to:", ["Chat", "Instructions"])

        if page == "Chat":
            st.divider()
            if st.button("🗑️ Clear Chat", use_container_width=True):
                st.session_state.messages = []
                st.rerun()

    # Routing
    if page == "Instructions":
        instructions_page()
    elif page == "Chat":
        chat_page()


# =========================
# 🔹 Run App
# =========================
if __name__ == "__main__":
    main()