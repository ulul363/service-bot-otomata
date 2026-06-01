import streamlit as st
from engine import ServiceBot
from style import load_style

st.set_page_config(
    page_title="Service Bot FSM",
    layout="centered"
)

load_style()

if "bot" not in st.session_state:
    st.session_state.bot = ServiceBot()

if "chat" not in st.session_state:
    st.session_state.chat = []

bot = st.session_state.bot

# first message
if not st.session_state.chat:
    st.session_state.chat.append(("bot", bot.menu()))

st.markdown(f"### 🤖 Status State: `{bot.state}`")
st.markdown("---")

# chat history
for role, msg in st.session_state.chat:
    if role == "user":
        st.markdown(f'<div class="chat-user">🧑 {msg}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="chat-bot">🤖 {msg}</div>', unsafe_allow_html=True)

user = st.chat_input("Ketik pesan...")

if user:
    st.session_state.chat.append(("user", user))
    reply = bot.step(user)
    st.session_state.chat.append(("bot", reply))
    st.rerun()

st.markdown("---")
st.markdown("## 🎟 Booking Queue")

if not bot.bookings:
    st.info("Belum ada booking.")
else:
    for b in bot.bookings[-5:]:
        st.markdown(f"""
        <div class="ticket">
        🎟 #{b['ticket']}<br>
        👤 {b['name']}<br>
        🚗 {b['vehicle']}<br>
        🔢 {b['plate']}<br>
        🛠 {b['service']}<br>
        📅 {b['date']} {b['time']}
        </div>
        """, unsafe_allow_html=True)