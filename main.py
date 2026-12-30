
import streamlit as st

from services.get_models_list import get_ollama_list
from services.get_title import get_chat_title
from services.chat_utilities import get_answer

from db.conversations import (
    create_new_conversation,
    add_message,
    get_conversation,
    get_all_conversations
)


st.set_page_config(
    page_title="chatgpt clone",
    page_icon="💬",
    layout="centered"
)

st.title("🤖 Local ChatGPT Clone")


# Load Ollama models
if "OLLAMA_MODELS" not in st.session_state:
    st.session_state.OLLAMA_MODELS = get_ollama_list()

selected_model = st.selectbox(
    "select model",
    st.session_state.OLLAMA_MODELS
)


# Initialize session state
st.session_state.setdefault("conversation_id", None)
st.session_state.setdefault("conversation_title", None)
st.session_state.setdefault("chat_history", [])


# Sidebar - Chat History
with st.sidebar:

    st.header("💬 Chat History")

    conversations = get_all_conversations()

    if st.button("➕ New Chat"):
        st.session_state.conversation_id = None
        st.session_state.conversation_title = None
        st.session_state.chat_history = []

        st.rerun()

    for cid, title in conversations.items():

        is_current = cid == st.session_state.conversation_id

        label = f"**{title}**" if is_current else title #If the conversation is selected, its title is displayed in bold.

        if st.button(label, key=f"conv_{cid}"):

            doc = get_conversation(cid) or {}

            st.session_state.conversation_id = cid

            st.session_state.conversation_title = doc.get(
                "title", "Untitled"
            )

            st.session_state.chat_history = [
                {
                    "role": m["role"],
                    "content": m["content"]
                }
                for m in doc.get("messages", [])
            ]

            st.rerun()


# Display previous chat messages
for msg in st.session_state.chat_history:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


# Get user input
user_query = st.chat_input("Ask ai.....")


if user_query:

    # Display user message
    st.chat_message("user").markdown(user_query)

    # Add user message to session state
    st.session_state.chat_history.append({
        "role": "user",
        "content": user_query
    })

    # Create new conversation if one doesn't exist
    if st.session_state.conversation_id is None:

        try:
            title = get_chat_title(selected_model, user_query) or "New Chat"

        except Exception:
            title = "New Chat"

        conv_id = create_new_conversation(
            title=title,
            role="user",
            content=user_query
        )

        st.session_state.conversation_id = conv_id
        st.session_state.conversation_title = title

    else:

        # Save user message to existing conversation
        add_message(
            st.session_state.conversation_id,
            "user",
            user_query
        ) #save the msg in mongodb new conversation otherwise in existing conv

    # Get assistant response
    with st.chat_message("assistant"):

        with st.spinner("Generating..."):
            assistant_text = get_answer(
                selected_model,
                st.session_state.chat_history
            )

        st.markdown(assistant_text)

    # Save assistant response in session state
    st.session_state.chat_history.append({
        "role": "assistant",
        "content": assistant_text
    })

    # Save assistant response in MongoDB
    add_message(
        st.session_state.conversation_id,
        "assistant",
        assistant_text
    )
