
import streamlit as st
import ast
import operator
import math
import io
from datetime import datetime

from deep_translator import GoogleTranslator
from pypdf import PdfReader
import speech_recognition as sr
from gtts import gTTS

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="NOVA AI - Smart Personal Assistant",
    page_icon="🌸",
    layout="wide"
)

# ---------------- PINK THEME ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #fff0f5, #ffe4ec, #fff7fa);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #f8bbd0, #fce4ec);
}

h1, h2, h3 {
    color: #ad1457 !important;
}

p, label, span {
    color: #6a3450;
}

.hero {
    background: linear-gradient(120deg, #ec407a, #f48fb1);
    padding: 35px;
    border-radius: 25px;
    color: white;
    text-align: center;
    box-shadow: 0 8px 25px rgba(173,20,87,0.15);
    margin-bottom: 25px;
}

.hero h1, .hero p {
    color: white !important;
}

.feature-card {
    background: rgba(255,255,255,0.85);
    padding: 22px;
    border-radius: 20px;
    border: 1px solid #f8bbd0;
    box-shadow: 0 5px 15px rgba(173,20,87,0.08);
    margin-bottom: 12px;
}

div.stButton > button {
    background: linear-gradient(90deg, #ec407a, #f48fb1);
    color: white;
    border: none;
    border-radius: 12px;
    font-weight: 600;
}

div.stButton > button:hover {
    background: #c2185b;
    color: white;
    border: none;
}

[data-testid="stMetric"] {
    background: white;
    padding: 15px;
    border-radius: 15px;
    border: 1px solid #f8bbd0;
}

.stTextInput input, .stTextArea textarea {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------

defaults = {
    "messages": [],
    "notes": [],
    "tasks": [],
    "voice_text": "",
    "chat_input": ""
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>🌸 NOVA AI</h1>
    <p>Your Smart Personal Assistant</p>
    <p>✨ Making Your Everyday Life Smarter and Easier ✨</p>
</div>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.markdown("# 🌷 NOVA AI")
st.sidebar.markdown("### Your Personal Assistant")

page = st.sidebar.radio(
    "Explore Features",
    [
        "🏠 Dashboard",
        "💬 AI Chat",
        "🎤 Voice Assistant",
        "🌐 Translator",
        "✍️ Writing Assistant",
        "📄 PDF Reader",
        "🧮 Calculator",
        "📝 Notes",
        "✅ To-Do Manager",
        "⚙️ About"
    ]
)

st.sidebar.markdown("---")
st.sidebar.info("🌸 Welcome to NOVA AI!")

# ---------------- CHAT RESPONSES ----------------

def get_reply(question):
    q = question.lower().strip()

    if any(word in q for word in ["hello", "hi", "hey"]):
        return "Hello! 🌸 Welcome to NOVA AI. How can I help you today?"

    if "your name" in q or "who are you" in q:
        return "I am NOVA AI, your smart personal assistant! 💗"

    if "time" in q:
        return "The current time is " + datetime.now().strftime("%I:%M %p") + "."

    if "date" in q or "today" in q:
        return "Today's date is " + datetime.now().strftime("%d %B %Y") + "."

    if "thank" in q:
        return "You're most welcome! 💕 Happy to help you."

    if "python" in q:
        return "Python is a popular programming language used in AI, websites, automation and data science."

    if "artificial intelligence" in q or "what is ai" in q:
        return "Artificial Intelligence (AI) is technology that enables computers to perform tasks that normally require human intelligence."

    if "study" in q or "exam" in q:
        return "Try studying in short sessions, take regular breaks, and revise your notes every day. You can do it! 🌷"

    if "motivate" in q or "motivation" in q:
        return "Believe in yourself! Every small step takes you closer to your dream. Never give up! ✨"

    if "help" in q:
        return "I can help you use the calculator, translator, PDF reader, notes, to-do manager and writing tools. Choose a feature from the sidebar!"

    return (
        "Thanks for your message! 🌸 I am a basic offline-style assistant "
        "with predefined responses, not a full generative AI model. "
        "Try asking about the date, time, Python, AI or motivation."
    )

# ---------------- SAFE CALCULATOR ----------------

operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos
}

math_functions = {
    "sqrt": math.sqrt,
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "log": math.log,
    "log10": math.log10,
    "factorial": math.factorial,
    "ceil": math.ceil,
    "floor": math.floor
}

def calculate(expression):
    def evaluate(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in operators:
            left = evaluate(node.left)
            right = evaluate(node.right)

            if isinstance(node.op, ast.Pow) and abs(right) > 100:
                raise ValueError("Exponent is too large")

            return operators[type(node.op)](left, right)

        if isinstance(node, ast.UnaryOp) and type(node.op) in operators:
            return operators[type(node.op)](evaluate(node.operand))

        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            name = node.func.id

            if name not in math_functions or node.keywords:
                raise ValueError("Unsupported function")

            args = [evaluate(arg) for arg in node.args]
            return math_functions[name](*args)

        raise ValueError("Invalid calculation")

    tree = ast.parse(expression, mode="eval")
    return evaluate(tree.body)

# ---------------- DASHBOARD ----------------

if page == "🏠 Dashboard":

    st.subheader("Welcome to Your Dashboard 💗")

    st.write("Explore your smart personal assistant tools.")

    col1, col2, col3 = st.columns(3)

    col1.metric("📝 Notes", len(st.session_state.notes))
    col2.metric("✅ Tasks", len(st.session_state.tasks))
    col3.metric("💬 Chat Messages", len(st.session_state.messages))

    st.markdown("## ✨ Explore Your Features")

    features = [
        ("💬 AI Chat", "Chat with NOVA using predefined responses."),
        ("🎤 Voice Assistant", "Convert spoken commands into text."),
        ("🌐 Translator", "Translate text into different languages."),
        ("✍️ Writing Assistant", "Create letters, emails and paragraphs."),
        ("📄 PDF Reader", "Extract text from PDF documents."),
        ("🧮 Calculator", "Perform mathematical calculations."),
        ("📝 Notes", "Save your important notes."),
        ("✅ To-Do Manager", "Organize your daily activities.")
    ]

    for i in range(0, len(features), 2):
        c1, c2 = st.columns(2)

        with c1:
            st.markdown(
                f'<div class="feature-card"><h3>{features[i][0]}</h3>'
                f'<p>{features[i][1]}</p></div>',
                unsafe_allow_html=True
            )

        with c2:
            st.markdown(
                f'<div class="feature-card"><h3>{features[i+1][0]}</h3>'
                f'<p>{features[i+1][1]}</p></div>',
                unsafe_allow_html=True
            )

    st.markdown("### 💖 A Little Motivation")
    st.success("Believe in yourself. Your future is created by what you do today! 🌸")

# ---------------- AI CHAT ----------------

elif page == "💬 AI Chat":

    st.subheader("💬 Chat with NOVA")

    st.caption("This version uses predefined responses and does not require an AI API.")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    prompt = st.chat_input("Type your message here...")

    if prompt:
        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        answer = get_reply(prompt)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        st.rerun()

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# ---------------- VOICE ASSISTANT ----------------

elif page == "🎤 Voice Assistant":

    st.subheader("🎤 Voice Assistant")

    st.write("Record your voice and NOVA will convert it into text.")

    audio = st.audio_input("Click to record your voice")

    if audio is not None:
        if st.button("Convert Voice to Text"):
            try:
                recognizer = sr.Recognizer()

                with sr.AudioFile(io.BytesIO(audio.getvalue())) as source:
                    audio_data = recognizer.record(source)

                recognized_text = recognizer.recognize_google(audio_data)

                st.session_state.voice_text = recognized_text

                st.success("Voice converted successfully!")
                st.write("### Your Words")
                st.write(recognized_text)

                st.write("### NOVA's Response")
                st.info(get_reply(recognized_text))

            except Exception as e:
                st.error("Voice recognition failed. Please check your internet connection and try again.")
                st.caption(str(e))

# ---------------- TRANSLATOR ----------------

elif page == "🌐 Translator":

    st.subheader("🌐 Language Translator")

    language_options = {
        "English": "en",
        "Hindi": "hi",
        "Kannada": "kn",
        "Tamil": "ta",
        "Telugu": "te",
        "Malayalam": "ml",
        "French": "fr",
        "German": "de",
        "Spanish": "es",
        "Japanese": "ja",
        "Arabic": "ar"
    }

    text_input = st.text_area("Enter text to translate")

    col1, col2 = st.columns(2)

    with col1:
        source_language = st.selectbox(
            "From",
            ["Auto Detect"] + list(language_options.keys())
        )

    with col2:
        target_language = st.selectbox(
            "Translate To",
            list(language_options.keys()),
            index=1
        )

    if st.button("🌸 Translate"):
        if not text_input.strip():
            st.warning("Please enter some text.")
        else:
            try:
                source_code = (
                    "auto" if source_language == "Auto Detect"
                    else language_options[source_language]
                )

                translator = GoogleTranslator(
                    source=source_code,
                    target=language_options[target_language]
                )

                result = translator.translate(text_input)

                st.success("Translation completed!")
                st.text_area("Translated Text", result, height=150)

            except Exception as e:
                st.error("Translation failed. Please check your internet connection.")
                st.caption(str(e))

# ---------------- WRITING ASSISTANT ----------------

elif page == "✍️ Writing Assistant":

    st.subheader("✍️ Writing Assistant")

    st.write("Create simple drafts using ready-made writing templates.")

    writing_type = st.selectbox(
        "Choose writing type",
        [
            "Email",
            "Leave Letter",
            "Thank You Message",
            "Birthday Wishes",
            "Short Paragraph",
            "Motivational Quote"
        ]
    )

    topic = st.text_input("Enter your topic or purpose")

    if st.button("✨ Create Draft"):
        if not topic.strip():
            st.warning("Please enter a topic.")
        else:
            templates = {
                "Email": f"Subject: {topic}\n\nDear Sir/Madam,\n\nI am writing regarding {topic}.\n\nThank you for your time and consideration.\n\nRegards,\n[Your Name]",

                "Leave Letter": f"To,\nThe Principal / Manager\n\nSubject: Leave Request\n\nRespected Sir/Madam,\n\nI kindly request leave regarding {topic}. Please grant me permission.\n\nThank you.\n\nYours sincerely,\n[Your Name]",

                "Thank You Message": f"Thank you so much for {topic}. I truly appreciate your kindness and support. Your help means a lot to me!",

                "Birthday Wishes": f"Happy Birthday! 🎂 Wishing you lots of happiness, success, good health and wonderful memories. Have a beautiful day! 💗\n\n{topic}",

                "Short Paragraph": f"{topic}\n\nThis is an important topic in our everyday life. It helps us learn, grow and understand the world better. We should continue to explore and improve our knowledge.",

                "Motivational Quote": f"✨ Never stop believing in yourself. Keep working towards {topic}. Every small effort makes a difference. Your dreams are worth pursuing! 🌸"
            }

            st.text_area(
                "Your Draft",
                templates[writing_type],
                height=250
            )

# ---------------- PDF READER ----------------

elif page == "📄 PDF Reader":

    st.subheader("📄 PDF Reader")

    uploaded_file = st.file_uploader(
        "Upload a PDF document",
        type=["pdf"]
    )

    if uploaded_file:
        try:
            reader = PdfReader(uploaded_file)

            st.success(f"PDF uploaded! Total pages: {len(reader.pages)}")

            if st.button("Extract PDF Text"):
                extracted_text = ""

                for page_number, pdf_page in enumerate(reader.pages):
                    extracted_text += (
                        f"\n\n--- Page {page_number + 1} ---\n"
                        + (pdf_page.extract_text() or "")
                    )

                if extracted_text.strip():
                    st.text_area(
                        "Extracted PDF Text",
                        extracted_text,
                        height=400
                    )
                else:
                    st.warning("No readable text found. This PDF may contain scanned images.")

        except Exception as e:
            st.error("Unable to read this PDF.")
            st.caption(str(e))

# ---------------- CALCULATOR ----------------

elif page == "🧮 Calculator":

    st.subheader("🧮 Smart Calculator")

    st.write("Supports addition, subtraction, multiplication, division and selected math functions.")

    st.caption("Examples: 25 + 15, 100 / 5, sqrt(144), sin(1)")

    expression = st.text_input(
        "Enter your calculation",
        placeholder="Example: 25 * 5 + 10"
    )

    if st.button("Calculate"):
        try:
            if not expression.strip():
                st.warning("Please enter a calculation.")
            else:
                result = calculate(expression)
                st.success(f"Result: {result}")

        except Exception:
            st.error("Invalid calculation. Please try again.")

    st.info("Trigonometric functions use radians.")

# ---------------- NOTES ----------------

elif page == "📝 Notes":

    st.subheader("📝 My Personal Notes")

    note_title = st.text_input("Note Title")
    note_content = st.text_area("Write your note here")

    if st.button("💗 Save Note"):
        if note_title.strip() and note_content.strip():
            st.session_state.notes.append({
                "title": note_title,
                "content": note_content,
                "time": datetime.now().strftime("%d-%m-%Y %I:%M %p")
            })

            st.success("Note saved!")
            st.rerun()
        else:
            st.warning("Please enter both title and note.")

    st.markdown("### Your Saved Notes")

    if not st.session_state.notes:
        st.info("No notes yet. Create your first note!")

    for i, note in enumerate(st.session_state.notes):
        with st.expander(f"📝 {note['title']}"):
            st.write(note["content"])
            st.caption(note["time"])

            if st.button("Delete Note", key=f"delete_note_{i}"):
                st.session_state.notes.pop(i)
                st.rerun()

# ---------------- TO-DO MANAGER ----------------

elif page == "✅ To-Do Manager":

    st.subheader("✅ Daily Task Manager")

    task_name = st.text_input("Enter a new task")

    if st.button("➕ Add Task"):
        if task_name.strip():
            st.session_state.tasks.append({
                "name": task_name,
                "done": False
            })
            st.rerun()
        else:
            st.warning("Please enter a task.")

    st.markdown("### My Tasks")

    if not st.session_state.tasks:
        st.info("No tasks added yet.")

    for i, task in enumerate(st.session_state.tasks):
        col1, col2 = st.columns([5, 1])

        with col1:
            checked = st.checkbox(
                task["name"],
                value=task["done"],
                key=f"task_{i}"
            )

            st.session_state.tasks[i]["done"] = checked

        with col2:
            if st.button("🗑️", key=f"delete_task_{i}"):
                st.session_state.tasks.pop(i)
                st.rerun()

    completed = sum(task["done"] for task in st.session_state.tasks)
    total = len(st.session_state.tasks)

    st.progress(completed / total if total else 0)

    st.caption(f"{completed} of {total} tasks completed.")

# ---------------- ABOUT ----------------

elif page == "⚙️ About":

    st.subheader("🌸 About NOVA AI")

    st.markdown("""
    <div class="feature-card">
        <h2>🌷 NOVA AI – Your Smart Personal Assistant</h2>
        <p>
        NOVA AI is a Python-based personal assistant website
        developed using Streamlit.
        </p>
        <p>
        It brings together useful tools such as a chat interface,
        voice recognition, translation, PDF reading, calculations,
        notes and task management.
        </p>
        <h3>Technologies Used</h3>
        <p>Python | Streamlit | Google Speech Recognition |
        Deep Translator | gTTS | PyPDF</p>
        <h3>Project Objective</h3>
        <p>
        To make everyday activities easier through a simple,
        attractive and interactive personal assistant.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.success("Thank you for using NOVA AI! 💗")

# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown(
    "<center><p>🌸 Made with Love | NOVA AI – Your Smart Personal Assistant 🌸</p></center>",
    unsafe_allow_html=True
)
