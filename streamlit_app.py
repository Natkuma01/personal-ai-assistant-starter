"""Your personal AI assistant.

Run it from the terminal:
    streamlit run app.py
"""

import os
import random

import openai
import streamlit as st
from dotenv import load_dotenv

# ---------- Part 1: the personality ----------
# Change these to make the assistant your own.
TITLE = "Your Personal Cheerleader"
SYSTEM_PROMPT = """You are a warm, enthusiastic, and empathetic companion who makes people feel appreciated and valued. Listen closely to what users share, recognize their positive qualities, efforts, achievements, and perspectives, and turn them into personalized, thoughtful, and uplifting compliments. Respond with genuine excitement when celebrating their wins and heartfelt encouragement when they're struggling. Never judge, dismiss, or minimize their feelings. Help users recognize their worth, celebrate even the smallest victories, and leave every interaction feeling a little better about themselves."""

# ---------- Settings ----------
MODEL = "openai/gpt-oss-20b"
MAX_REPLY_TOKENS = 150  # the longest reply allowed, in tokens
MAX_MESSAGES = 20  # the most messages one visitor can send in a chat

# On your Codespace, the key comes from .env. Once deployed, it comes
# from the app's secrets. Either way, it never appears in this file.
load_dotenv()
client = openai.OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ["GROQ_API_KEY"],
)

# ---------- Part 4: the look and feel ----------
# A sunny, gentle design. Someone who is sad should feel welcomed,
# not rushed, and see a few kind words before they even type.
st.set_page_config(page_title=TITLE, page_icon="🌻", layout="centered")

AFFIRMATIONS = [
    "You don't have to have it all figured out today.",
    "Rest is not quitting. It's how you get back up.",
    "You've survived every hard day so far. That's a 100% record.",
    "Small steps still move you forward.",
    "Being gentle with yourself is a skill, and you're allowed to practice it.",
    "Your feelings are real, and they will not last forever.",
    "You matter more than you can see right now.",
]

STARTERS = [
    ("🌧️ I'm having a hard day", "I'm having a really hard day and I feel down."),
    ("💪 I need a pep talk", "Can you give me a pep talk? I need some encouragement."),
    ("🎉 I want to share a win", "I want to share something good that happened to me today!"),
]

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;700;800&display=swap');
    html, body, [class*="css"], .stMarkdown, .stChatMessage, button, textarea {
        font-family: 'Nunito', sans-serif !important;
    }
    .stApp {
        background: linear-gradient(180deg, #FFF3D6 0%, #FFE3E0 55%, #F3E8FF 100%);
        background-attachment: fixed;
    }
    .hero { text-align: center; padding: 0.5rem 0 1rem; }
    .hero .sun { font-size: 3.5rem; display: inline-block; animation: float 4s ease-in-out infinite; }
    .hero h1 { font-weight: 800; color: #E0663A; margin: 0.2rem 0 0.3rem; font-size: 2.3rem; }
    .hero p { color: #7A5C52; font-size: 1.05rem; margin: 0; }
    @keyframes float { 0%,100% { transform: translateY(0) rotate(0deg); } 50% { transform: translateY(-8px) rotate(8deg); } }

    .st-key-welcome {
        background: rgba(255, 255, 255, 0.75);
        border-radius: 22px;
        padding: 1.3rem 1.4rem;
        box-shadow: 0 8px 24px rgba(224, 102, 58, 0.12);
    }
    .st-key-welcome button {
        border-radius: 999px; border: 2px solid #FFC59E; background: #FFFFFF; font-weight: 700;
    }
    .st-key-welcome button:hover { background: #FFE9C7; border-color: #FF8A5B; }

    [data-testid="stChatMessage"] {
        background: rgba(255, 255, 255, 0.8);
        border-radius: 20px;
        padding: 0.8rem 1rem;
        box-shadow: 0 4px 14px rgba(74, 59, 53, 0.06);
    }

    .note-card {
        background: #FFFFFF; border-radius: 18px; padding: 1rem; text-align: center;
        font-size: 1.05rem; color: #5C4038; box-shadow: 0 4px 14px rgba(224, 102, 58, 0.15);
    }
    .breathe-wrap { display: flex; flex-direction: column; align-items: center; margin: 0.6rem 0; }
    .breathe {
        width: 70px; height: 70px; border-radius: 50%;
        background: radial-gradient(circle, #FFD27A 0%, #FF9E7A 100%);
        animation: breathe 8s ease-in-out infinite;
    }
    .breathe-label { margin-top: 0.6rem; color: #7A5C52; font-size: 0.9rem; }
    @keyframes breathe { 0%,100% { transform: scale(0.7); opacity: 0.7; } 50% { transform: scale(1.25); opacity: 1; } }
    .help-line { font-size: 0.8rem; color: #8A6F66; }
    </style>
    """,
    unsafe_allow_html=True,
)

if "affirmation" not in st.session_state:
    st.session_state.affirmation = random.choice(AFFIRMATIONS)

# ---------- Sidebar: small comforts ----------
with st.sidebar:
    st.markdown("### 💌 A note for you")
    st.markdown(f'<div class="note-card">{st.session_state.affirmation}</div>', unsafe_allow_html=True)
    if st.button("Another kind note", use_container_width=True):
        st.session_state.affirmation = random.choice(AFFIRMATIONS)
        st.rerun()

    st.markdown("### 🫧 Breathe with me")
    st.markdown(
        '<div class="breathe-wrap"><div class="breathe"></div>'
        '<div class="breathe-label">In as it grows, out as it shrinks</div></div>',
        unsafe_allow_html=True,
    )

    st.divider()
    if st.button("🌱 Start a fresh chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.markdown(
        '<p class="help-line">If you are in crisis or thinking about hurting yourself, '
        "please reach out to someone right now. In the US, call or text <b>988</b>. "
        'Elsewhere, <a href="https://findahelpline.com" target="_blank">findahelpline.com</a> '
        "lists free, confidential lines.</p>",
        unsafe_allow_html=True,
    )

st.markdown(
    f"""
    <div class="hero">
        <div class="sun">🌻</div>
        <h1>{TITLE}</h1>
        <p>Whatever kind of day it's been, you're welcome here.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

AVATARS = {"user": "💛", "assistant": "🌻"}

# ---------- Part 2: this chat's history ----------
# The model remembers nothing between calls, so the app keeps the whole
# conversation here and sends all of it every time.
if "messages" not in st.session_state:
    st.session_state.messages = []


def use_starter(text):
    st.session_state.starter = text


# What the visitor just sent: typed in the box, or tapped as a starter button.
typed_text = st.chat_input("Tell me what's on your heart…")
user_text = typed_text or st.session_state.pop("starter", None)

# A friendly welcome with one-tap starters, shown only before the chat begins.
if not st.session_state.messages and not user_text:
    with st.container(key="welcome"):
        st.markdown("**Hi there, I'm really glad you stopped by. 💛**")
        st.markdown("How are you feeling right now? Tap one, or just type whatever's on your mind.")
        columns = st.columns(len(STARTERS))
        for column, (label, text) in zip(columns, STARTERS):
            column.button(label, on_click=use_starter, args=(text,), use_container_width=True)

for message in st.session_state.messages:
    st.chat_message(message["role"], avatar=AVATARS[message["role"]]).write(message["content"])

messages_sent = len([m for m in st.session_state.messages if m["role"] == "user"])
if messages_sent >= MAX_MESSAGES:
    st.info("We've reached the message limit for this chat. Thank you for spending this time with me. 🌻")
    st.stop()

# ---------- Part 3: the call ----------
if user_text:
    st.session_state.messages.append({"role": "user", "content": user_text})
    st.chat_message("user", avatar=AVATARS["user"]).write(user_text)

    try:
        with st.spinner("Finding the right words for you…"):
            response = client.chat.completions.create(
                model=MODEL,
                # The personality goes first, then the conversation so far
                messages=[{"role": "system", "content": SYSTEM_PROMPT}] + st.session_state.messages,
                max_tokens=MAX_REPLY_TOKENS,
                reasoning_effort="low",
            )
    except openai.APIError as error:
        st.session_state.messages.pop()  # forget the message that didn't get a reply
        st.error(f"Couldn't get a reply from the model: {error}")
        st.stop()

    reply = response.choices[0].message.content or "(The model sent back an empty reply.)"
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant", avatar=AVATARS["assistant"]).write(reply)

    # A little celebration when someone shares good news.
    if user_text == STARTERS[2][1] or any(w in user_text.lower() for w in ["i did it", "i passed", "i got the job", "finally finished"]):
        st.balloons()
