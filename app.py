import streamlit as st

st.set_page_config(
    page_title="LONEGIRL",
    page_icon="💖",
    layout="centered"
)

if "page" not in st.session_state:
    st.session_state.page = 1

if "messages" not in st.session_state:
    st.session_state.messages = []

if "language" not in st.session_state:
    st.session_state.language = "Tamil"

if "role" not in st.session_state:
    st.session_state.role = "Friend"

if "memory" not in st.session_state:
    st.session_state.memory = "Shared Memory"

st.title("💖 LONEGIRL")

if st.session_state.page == 1:
    st.header("🏠 Welcome")
    st.write("Welcome to LONEGIRL")
    st.write("Your AI Companion ❤️")

    if st.button("Get Started ➡️"):
        st.session_state.page = 2
        st.rerun()

elif st.session_state.page == 2:
    st.header("🌍 Language Settings")

    languages = [
        "Tamil", "English", "Tanglish",
        "Hindi", "Telugu", "Malayalam",
        "Kannada", "Bengali", "Japanese",
        "French", "Spanish", "Arabic", "Other"
    ]

    st.session_state.language = st.selectbox(
        "Choose your language",
        languages,
        index=languages.index(st.session_state.language)
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("⬅️ Back"):
            st.session_state.page = 1
            st.rerun()

    with col2:
        if st.button("Next ➡️"):
            st.session_state.page = 3
            st.rerun()

elif st.session_state.page == 3:
    st.header("❤️ Choose Your Relationship")

    roles = ["Friend", "Teacher", "Amma", "Appa"]

    st.session_state.role = st.selectbox(
        "Who do you need today?",
        roles,
        index=roles.index(st.session_state.role)
    )

    st.subheader("🧠 Memory Settings")

    st.session_state.memory = st.radio(
        "How should LONEGIRL remember?",
        ["Shared Memory", "Fresh Start"],
        index=["Shared Memory", "Fresh Start"].index(
            st.session_state.memory
        )
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("⬅️ Back"):
            st.session_state.page = 2
            st.rerun()

    with col2:
        if st.button("Next ➡️"):
            if st.session_state.memory == "Fresh Start":
                st.session_state.messages = []
            st.session_state.page = 4
            st.rerun()

elif st.session_state.page == 4:
    st.header("💬 Chat with LONEGIRL")

    st.write(f"Your LONEGIRL {st.session_state.role}")
    st.write(f"Language: {st.session_state.language}")

    if st.button("🗑️ Start New Conversation"):
        st.session_state.messages = []
        st.rerun()

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    user_message = st.chat_input("Type your message...")

    if user_message:
        st.session_state.messages.append(
            {"role": "user", "content": user_message}
        )

        reply = (
            f"Hello! ❤️ I am your LONEGIRL "
            f"{st.session_state.role}. "
            "I am happy to talk with you!"
        )

        st.session_state.messages.append(
            {"role": "assistant", "content": reply}
        )

        st.rerun()

    if st.button("⬅️ Back"):
        st.session_state.page = 3
        st.rerun()