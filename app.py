
import streamlit as st
from agent import agent

# Page settings
st.set_page_config(
    page_title="Saffron Courtyard AI",
    page_icon="🍽️",
    layout="centered"
)

# Page heading
st.title("🍽️ Saffron Courtyard")
st.subheader("Your Restaurant AI Assistant")

st.write(
    "Welcome! Ask me about our menu, prices, "
    "table reservations, and food delivery."
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Initialize AI conversation memory
if "message_history" not in st.session_state:
    st.session_state.message_history = []

# Display previous conversation
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Customer input
user_prompt = st.chat_input("How can I help you today?")

if user_prompt:

    # Display customer message
    st.session_state.messages.append({
        "role": "user",
        "content": user_prompt
    })

    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:
                result = agent.run_sync(
                    user_prompt,
                    message_history=st.session_state.message_history
                )

                response = result.output

                # Save complete AI conversation history
                st.session_state.message_history = result.all_messages()

            except Exception as e:
                response = (
                    f"Sorry, something went wrong: {e}"
                )

        st.markdown(response)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

# Clear conversation
if st.button("Clear Chat"):

    st.session_state.messages = []
    st.session_state.message_history = []

    st.rerun()
