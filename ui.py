import streamlit as st
import requests

st.set_page_config(page_title="Customer Support Chatbot", page_icon="💬")

st.title("Customer Support Chatbot")
st.markdown("Ask me questions about your account, orders, shipping, refunds, etc.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("How can I help you today?"):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Send request to FastAPI backend
    try:
        response = requests.post("http://127.0.0.1:9000/chat", json={"message": prompt})
        if response.status_code == 200:
            data = response.json()
            bot_response = data.get("response", "I didn't understand that.")
            # Optionally display meta info
            intent = data.get("intent", "N/A")
            confidence = data.get("intent_confidence", 0.0)
            st.session_state.messages.append({"role": "assistant", "content": bot_response})
            with st.chat_message("assistant"):
                st.markdown(bot_response)
                with st.expander("Show Bot Thoughts"):
                    st.json(data)
        else:
            bot_response = "Sorry, I am having trouble connecting to the server."
            st.session_state.messages.append({"role": "assistant", "content": bot_response})
            with st.chat_message("assistant"):
                st.markdown(bot_response)
    except requests.exceptions.ConnectionError:
        bot_response = "Error: Cannot connect to the FastAPI backend. Make sure it is running."
        st.session_state.messages.append({"role": "assistant", "content": bot_response})
        with st.chat_message("assistant"):
            st.error(bot_response)
