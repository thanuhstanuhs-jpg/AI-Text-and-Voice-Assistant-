
import streamlit as st
import wikipedia
import ast
import operator
import io
from deep_translator import GoogleTranslator
from gtts import gTTS
import speech_recognition as sr
from datetime import datetime

st.set_page_config(
    page_title="AI Personal Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Based Personal Assistant")
st.caption("Your personal assistant using text and voice commands")

# Safe calculator
OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod
}

def calculate(expression):
    def evaluate(node):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](
                evaluate(node.left), evaluate(node.right)
            )
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            value = evaluate(node.operand)
            return value if isinstance(node.op, ast.UAdd) else -value
        raise ValueError("Invalid calculation")

    return evaluate(ast.parse(expression, mode="eval").body)

def assistant_reply(message):
    text = message.strip()
    lower = text.lower()

    if not text:
        return "Please enter a message."

    if lower.startswith("calculate "):
        try:
            return f"Answer: {calculate(text[10:])}"
        except Exception:
            return "Sorry, I could not calculate that."

    if lower.startswith("translate "):
        try:
            parts = text[10:].rsplit(" to ", 1)
            if len(parts) != 2:
                return "Example: translate hello to French"
            return GoogleTranslator(
                source="auto",
                target=parts[1].strip().lower()
            ).translate(parts[0])
        except Exception:
            return "Translation failed. Check the language name."

    if lower.startswith("wiki "):
        try:
            return wikipedia.summary(text[5:], sentences=3)
        except Exception:
            return "Sorry, I couldn't find that Wikipedia topic."

    if "time" in lower:
        return "Current time: " + datetime.now().strftime("%I:%M %p")

    if any(word in lower for word in ["hello", "hi", "hey"]):
        return "Hello! Welcome to your AI Personal Assistant. How can I help?"

    if "your name" in lower:
        return "I am your AI Personal Assistant."

    return (
        "I can help you with calculations, translations, Wikipedia searches "
        "and simple questions. Try: calculate 25*4, "
        "translate hello to French, or wiki Artificial Intelligence."
    )

def make_speech(text):
    audio_buffer = io.BytesIO()
    gTTS(text=text, lang="en").write_to_fp(audio_buffer)
    audio_buffer.seek(0)
    return audio_buffer

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.header("✨ Assistant Features")
    st.write("💬 Text conversation")
    st.write("🎤 Voice input")
    st.write("🔊 Spoken responses")
    st.write("🌍 Translation")
    st.write("🧮 Calculator")
    st.write("📚 Wikipedia search")

    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()

# Chat display
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Text chat
prompt = st.chat_input("Type your message here...")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    answer = assistant_reply(prompt)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
    st.rerun()

st.divider()

# Voice assistant
st.subheader("🎤 Voice Assistant")
st.write("Record your voice and receive a written and spoken response.")

audio = st.audio_input("Record your question")

if st.button("Process Voice", type="primary"):
    if audio is None:
        st.warning("Please record your voice first.")
    else:
        try:
            recognizer = sr.Recognizer()
            with sr.AudioFile(io.BytesIO(audio.getvalue())) as source:
                recorded_audio = recognizer.record(source)

            question = recognizer.recognize_google(recorded_audio)
            answer = assistant_reply(question)

            st.success("Voice recognized!")
            st.write("**You said:**", question)
            st.write("**Assistant:**", answer)

            speech = make_speech(answer)
            st.audio(speech, format="audio/mp3")

            st.session_state.messages.extend([
                {"role": "user", "content": question},
                {"role": "assistant", "content": answer}
            ])

        except sr.UnknownValueError:
            st.error("Sorry, I could not understand your voice.")
        except Exception as error:
            st.error(f"Voice processing error: {error}")

st.divider()
st.caption("AI Based Personal Assistant | Python Project")
