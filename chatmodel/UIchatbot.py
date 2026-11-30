
import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, AIMessage, HumanMessage

load_dotenv()

model = init_chat_model("groq:openai/gpt-oss-120b")

st.set_page_config(
    page_title="Personality AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Personality AI Chatbot")
st.write("Choose your chatbot personality and start chatting!")

# Select chatbot personality
st.subheader("Choose Your Bot")

choice = st.radio(
    "Select a personality:",
    ["😂 Funny Mode", "😡 Angry Mode", "😢 Sad Mode"],
    horizontal=True
)

# Set personality
if choice == "😡 Angry Mode":
    mode = "You are an angry AI agent. You respond aggressively and impatiently."

elif choice == "😂 Funny Mode":
    mode = "You are a very funny AI agent. You respond with humor and jokes."

else:
    mode = "You are a very sad AI agent. You respond in a sad and emotional tone."

# Initialize chat history
if "message" not in st.session_state:
    st.session_state.message = [SystemMessage(content=mode)]

# Reset conversation if personality changes
if "mode" not in st.session_state:
    st.session_state.mode = mode

if st.session_state.mode != mode:
    st.session_state.message = [SystemMessage(content=mode)]
    st.session_state.mode = mode
    st.rerun()

# Reset button
if st.button("🔄 Reset Chat"):
    st.session_state.message = [SystemMessage(content=mode)]
    st.rerun()

st.divider()

# Display conversation
for msg in st.session_state.message:

    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)

    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.write(msg.content)

# Chat input
prompt = st.chat_input("Type your message...")

if prompt:

    if prompt.strip() == "0":
        st.session_state.message = [SystemMessage(content=mode)]
        st.rerun()

    st.session_state.message.append(HumanMessage(content=prompt))

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = model.invoke(st.session_state.message)
            st.write(response.content)

    st.session_state.message.append(
        AIMessage(content=response.content)
    )
