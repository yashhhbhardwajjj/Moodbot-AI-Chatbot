
from dotenv import load_dotenv
load_dotenv()

try:
    import streamlit as st # type: ignore
except ImportError:
    raise ImportError("Please install streamlit: pip install streamlit")

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

st.set_page_config(
    page_title="MoodBot AI",
    page_icon="🤖",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    padding-top: 1rem;
}

.stChatMessage {
    border-radius: 15px;
}

.title {
    text-align: center;
    font-size: 3rem;
    font-weight: bold;
    margin-bottom: 10px;
}

.subtitle {
    text-align: center;
    color: gray;
    margin-bottom: 20px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">🤖 MoodBot AI</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Choose a personality and start chatting</div>',
    unsafe_allow_html=True
)

# Sidebar
with st.sidebar:
    st.header("⚙️ AI Personality")

    mode_name = st.radio(
        "Select Mode",
        ["😡 Angry", "😂 Funny", "😢 Sad"]
    )

    if mode_name == "😡 Angry":
        mode = (
            "You are an angry AI agent. "
            "You respond aggressively and impatiently."
        )

    elif mode_name == "😂 Funny":
        mode = (
            "You are a very funny AI agent. "
            "You respond with humor and jokes."
        )

    else:
        mode = (
            "You are a sad AI agent. "
            "You respond with sadness and emotional tone."
        )

# Model
model = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0.9
)

# Session State
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content=mode)
    ]

# Reset chat when mode changes
if "current_mode" not in st.session_state:
    st.session_state.current_mode = mode

if st.session_state.current_mode != mode:
    st.session_state.current_mode = mode
    st.session_state.messages = [
        SystemMessage(content=mode)
    ]

# Display Chat History
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.markdown(msg.content)

    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(msg.content)

# User Input
prompt = st.chat_input("Type your message...")

if prompt:
    st.session_state.messages.append(
        HumanMessage(content=prompt)
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    response = model.invoke(st.session_state.messages)

    st.session_state.messages.append(
        AIMessage(content=response.content)
    )

    with st.chat_message("assistant"):
        st.markdown(response.content)

