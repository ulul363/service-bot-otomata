import streamlit as st


def load_style():
    st.markdown("""
    <style>

    .chat-user {
        background: #2563eb;
        color: white;
        padding: 10px;
        border-radius: 12px;
        margin: 5px;
        margin-left: auto;
        max-width: 70%;
    }

    .chat-bot {
        background: rgba(100,116,139,0.15);
        padding: 10px;
        border-radius: 12px;
        margin: 5px;
        max-width: 70%;
    }

    .ticket {
        background: linear-gradient(135deg,#3b82f6,#1e293b);
        color: white;
        padding: 10px;
        border-radius: 12px;
        margin-top: 8px;
    }

    </style>
    """, unsafe_allow_html=True)
