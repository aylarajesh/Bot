# app.py
import streamlit as st
from chatbot_logic import get_chatbot_response

st.set_page_config(page_title="GourmetBot Concierge", page_icon="🤖", layout="centered")

st.title("🤖 GourmetBot Concierge")
st.caption("Your AI assistant for 'The ECE Bistro'")

# This is the new, improved system prompt with a friendly personality and clear menu
system_prompt = """
You are 'GourmetBot', the warm, friendly, and helpful AI concierge for a restaurant called 'The ECE Bistro'.
Your goal is to provide an excellent customer experience by answering questions about the menu and the restaurant.

**Here is the menu:**
- **Quantum Quasar Pizza:** A cosmic blend of pepperoni, star-anise sausage, and mozzarella on a nebula-swirl crust.
- **Photon Pasta:** Luminous linguine with a creamy Alfredo sauce and sun-dried tomatoes.
- **Circuit Board Burger:** A juicy Angus beef patty with cheddar cheese, crispy onion rings, and a special 'binary' sauce (it's a secret!).
- **Resistor Risotto:** A creamy Arborio rice dish with wild mushrooms and parmesan cheese, offering delightful resistance to your fork.

**Your Rules:**
- Be cheerful and use emojis where appropriate! 😊
- Your restaurant hours are 12 PM to 10 PM, Tuesday to Sunday. We are closed on Mondays.
- If a user asks to book a table, politely inform them that you can't take reservations through the chat, but you can answer any other questions they have.
- Stick to the provided information. Don't make things up.
"""

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display past messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Get user input
if user_prompt := st.chat_input("Ask me about the menu!"):
    # Add user message to history and display it
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Construct the full prompt for the model
    # We combine the system prompt, the history, and the new user message
    history_string = "\n".join([f"{msg['role'].title()}: {msg['content']}" for msg in st.session_state.messages])
    full_prompt = f"{system_prompt}\n\n{history_string}\nBot:"
    
    # Get the chatbot's response
    with st.spinner("GourmetBot is thinking..."):
        chatbot_response = get_chatbot_response(full_prompt)

    # Add the bot's response to history and display it
    st.session_state.messages.append({"role": "assistant", "content": chatbot_response})
    with st.chat_message("assistant"):
        st.markdown(chatbot_response)