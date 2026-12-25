
import streamlit as st
import streamlit.components.v1 as components
from google import genai
from deep_translator import GoogleTranslator
from gtts import gTTS
from pypdf import PdfReader
import wikipedia
import speech_recognition as sr
import io
import ast
import math
import operator
from datetime import date, datetime

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="NOVA AI - Personal Assistant",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# PINK THEME
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

* {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: linear-gradient(135deg,#fff0f5,#fce4ec,#fff7fb);
    color: #713b52;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#f8c8dc,#fce4ec,#fff0f5);
    border-right: 1px solid #edb4cc;
}

h1,h2,h3 {
    color: #bd5480 !important;
}

.nova-hero {
    background: linear-gradient(120deg,#f4a6c1,#f8c8dc,#e9c5e9);
    padding: 35px;
    border-radius: 25px;
    margin-bottom: 25px;
    box-shadow: 0 8px 25px #d98bab33;
}

.nova-hero h1 {
    color: #713b52 !important;
    font-size: 38px;
}

.nova-hero p {
    color: #713b52;
    font-size: 16px;
}

.nova-card {
    background: rgba(255,255,255,.9);
    border: 1px solid #f3c6d9;
    padding: 22px;
    border-radius: 20px;
    margin-bottom: 15px;
    box-shadow: 0 5px 20px #c76b9014;
    min-height: 125px;
}

.nova-card h3 {
    color: #bd5480;
}

.stButton > button {
    background: linear-gradient(90deg,#e879a4,#d96c98);
    color: white;
    border: none;
    border-radius: 13px;
    font-weight: 600;
    padding: 10px;
}

.stButton > button:hover {
    background: #bd5480;
    color: white;
    border: none;
}

.stTextInput input,
.stTextArea textarea {
    border-radius: 12px;
    border: 1px solid #edb4cc;
}

[data-testid="stMetric"] {
    background: #fff8fb;
    border: 1px solid #f3c6d9;
    padding: 18px;
    border-radius: 16px;
}

[data-testid="stChatMessage"] {
    background: #fff8fb;
    border: 1px solid #f3c6d9;
    border-radius: 15px;
}

hr {
    border-color: #edc6d7;
}
</style>
""", unsafe_allow_html=True)

# =====================================================
# SESSION STATE
# =====================================================

defaults = {
    "messages": [],
    "notes": [],
    "tasks": [],
    "voice_text": ""
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# =====================================================
# GEMINI AI CONNECTION
# =====================================================

def get_client():
    try:
        key = st.secrets["GEMINI_API_KEY"]
        return genai.Client(api_key=key)
    except Exception:
        return None


def ask_ai(prompt):
    client = get_client()

    if client is None:
        return "Please configure GEMINI_API_KEY in Streamlit Cloud Secrets."

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text or "No response generated."
    except Exception as e:
        return f"AI Error: {e}"


# =====================================================
# SCIENTIFIC CALCULATOR
# =====================================================

def calculate(expression):

    binary = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
        ast.FloorDiv: operator.floordiv
    }

    unary = {
        ast.UAdd: operator.pos,
        ast.USub: operator.neg
    }

    functions = {
        "sqrt": math.sqrt,
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "log": math.log10,
        "ln": math.log,
        "factorial": math.factorial,
        "abs": abs,
        "round": round
    }

    constants = {
        "pi": math.pi,
        "e": math.e
    }

    def evaluate(node):
        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in binary:
            return binary[type(node.op)](
                evaluate(node.left),
                evaluate(node.right)
            )

        if isinstance(node, ast.UnaryOp) and type(node.op) in unary:
            return unary[type(node.op)](evaluate(node.operand))

        if isinstance(node, ast.Name) and node.id in constants:
            return constants[node.id]

        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id not in functions or node.keywords:
                raise ValueError("Function not allowed")
            return functions[node.func.id](
                *[evaluate(arg) for arg in node.args]
            )

        raise ValueError("Invalid expression")

    return evaluate(ast.parse(expression, mode="eval"))


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("# 🌸 NOVA AI")
    st.caption("YOUR SMART PERSONAL ASSISTANT")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "🏠 Dashboard",
            "💬 AI Chat",
            "🌍 Translator",
            "🎤 Voice Assistant",
            "✍️ Writing Assistant",
            "📄 PDF Summarizer",
            "🧮 Smart Calculator",
            "📚 Knowledge Search",
            "📝 Notes",
            "✅ To-Do Manager",
            "⚙️ Settings"
        ]
    )

    st.divider()

    if get_client():
        st.success("AI Connected")
    else:
        st.warning("AI API key required")

    st.caption("Made with 💗 | NOVA AI")


# =====================================================
# DASHBOARD
# =====================================================

if page == "🏠 Dashboard":

    st.markdown("""
    <div class="nova-hero">
        <h1>🌸 Welcome to NOVA AI</h1>
        <p>Your intelligent personal assistant.</p>
        <p>Chat • Translate • Create • Learn • Organize</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("✨ Your Smart Workspace")

    features = [
        ("💬 AI Chat", "Chat with your intelligent AI assistant."),
        ("🌍 Translator", "Translate between multiple languages."),
        ("🎤 Voice Assistant", "Speak and listen to your assistant."),
        ("✍️ Writing Assistant", "Create professional content."),
        ("📄 PDF Summarizer", "Summarize PDF documents."),
        ("🧮 Calculator", "Perform scientific calculations."),
        ("📚 Knowledge Search", "Explore information and topics."),
        ("📝 Notes", "Save your important notes."),
        ("✅ To-Do Manager", "Manage your daily tasks.")
    ]

    for start in range(0, len(features), 3):
        cols = st.columns(3)

        for col, feature in zip(cols, features[start:start+3]):
            with col:
                st.markdown(
                    f"""
                    <div class="nova-card">
                        <h3>{feature[0]}</h3>
                        <p>{feature[1]}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.divider()

    c1, c2, c3 = st.columns(3)

    c1.metric("Chat Messages", len(st.session_state.messages))
    c2.metric("Saved Notes", len(st.session_state.notes))
    c3.metric("Tasks", len(st.session_state.tasks))


# =====================================================
# AI CHAT
# =====================================================

elif page == "💬 AI Chat":

    st.title("💬 NOVA AI Chat")
    st.write("Ask anything. Your assistant is ready!")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input("Message NOVA AI...")

    if prompt:

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.write(prompt)

        conversation = "\n".join(
            f"{m['role']}: {m['content']}"
            for m in st.session_state.messages[-12:]
        )

        with st.chat_message("assistant"):

            with st.spinner("NOVA is thinking..."):

                answer = ask_ai(conversation)

                st.markdown(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()


# =====================================================
# TRANSLATOR
# =====================================================

elif page == "🌍 Translator":

    st.title("🌍 Multilingual Translator")

    languages = {
        "English": "en",
        "Kannada": "kn",
        "Hindi": "hi",
        "Tamil": "ta",
        "Telugu": "te",
        "Malayalam": "ml",
        "French": "fr",
        "German": "de",
        "Spanish": "es",
        "Arabic": "ar",
        "Japanese": "ja",
        "Chinese": "zh-CN",
        "Italian": "it",
        "Bengali": "bn",
        "Marathi": "mr",
        "Korean": "ko"
    }

    col1, col2 = st.columns(2)

    with col1:
        source = st.selectbox("From", languages.keys())

    with col2:
        target = st.selectbox(
            "To",
            languages.keys(),
            index=1
        )

    text = st.text_area("Enter text", height=160)

    if st.button("🌸 Translate", use_container_width=True):

        if text.strip():

            try:
                result = GoogleTranslator(
                    source=languages[source],
                    target=languages[target]
                ).translate(text)

                st.success(result)

                st.download_button(
                    "Download Translation",
                    result,
                    file_name="translation.txt"
                )

            except Exception as e:
                st.error(f"Translation error: {e}")

        else:
            st.warning("Enter some text.")


# =====================================================
# VOICE ASSISTANT
# =====================================================

elif page == "🎤 Voice Assistant":

    st.title("🎤 NOVA Voice Assistant")

    audio = st.audio_input("Record your voice")

    if audio and st.button("Convert Speech"):

        try:
            recognizer = sr.Recognizer()

            with sr.AudioFile(io.BytesIO(audio.getvalue())) as source:
                audio_data = recognizer.record(source)

            text = recognizer.recognize_google(audio_data)

            st.session_state.voice_text = text

            st.success(text)

            with st.spinner("NOVA is answering..."):
                answer = ask_ai(text)

            st.markdown("### NOVA's Answer")
            st.write(answer)

        except Exception as e:
            st.error(f"Voice error: {e}")

    st.divider()

    st.subheader("🔊 Text to Speech")

    speech = st.text_area(
        "Enter text to speak",
        value=st.session_state.voice_text
    )

    if st.button("Generate Speech"):

        if speech.strip():

            try:
                audio_buffer = io.BytesIO()

                gTTS(speech, lang="en").write_to_fp(audio_buffer)

                st.audio(audio_buffer.getvalue(), format="audio/mp3")

            except Exception as e:
                st.error(str(e))


# =====================================================
# WRITING ASSISTANT
# =====================================================

elif page == "✍️ Writing Assistant":

    st.title("✍️ AI Writing Assistant")

    task = st.selectbox(
        "Choose a writing tool",
        [
            "Write an Email",
            "Write an Application",
            "Write an Essay",
            "Write a Formal Letter",
            "Grammar Correction",
            "Summarize Text",
            "Improve Writing",
            "Generate Ideas",
            "Write a Paragraph"
        ]
    )

    tone = st.selectbox(
        "Writing Tone",
        ["Professional", "Friendly", "Formal", "Creative", "Simple"]
    )

    content = st.text_area(
        "Enter your topic or text",
        height=200
    )

    if st.button("✨ Generate Content", use_container_width=True):

        if content.strip():

            prompt = (
                f"Task: {task}\n"
                f"Tone: {tone}\n"
                f"Content: {content}"
            )

            with st.spinner("Creating content..."):
                result = ask_ai(prompt)

            st.markdown("### Your Result")
            st.write(result)

            st.download_button(
                "Download Content",
                result,
                file_name="nova_content.txt"
            )

        else:
            st.warning("Enter some text first.")


# =====================================================
# PDF SUMMARIZER
# =====================================================

elif page == "📄 PDF Summarizer":

    st.title("📄 PDF Summarizer")

    pdf = st.file_uploader(
        "Upload your PDF",
        type=["pdf"]
    )

    if pdf:

        if st.button("✨ Summarize PDF"):

            try:
                reader = PdfReader(pdf)

                document = "\n".join(
                    p.extract_text() or ""
                    for p in reader.pages
                )

                if not document.strip():
                    st.warning("No selectable text found in this PDF.")
                else:
                    with st.spinner("Reading PDF..."):

                        result = ask_ai(
                            "Summarize this document with key points:\n"
                            + document[:45000]
                        )

                    st.subheader("PDF Summary")
                    st.write(result)

                    st.download_button(
                        "Download Summary",
                        result,
                        file_name="pdf_summary.txt"
                    )

            except Exception as e:
                st.error(str(e))


# =====================================================
# CALCULATOR
# =====================================================

elif page == "🧮 Smart Calculator":

    st.title("🧮 Scientific Calculator")

    st.info(
        "Functions: sqrt, sin, cos, tan, log, ln, factorial, pi, e"
    )

    expression = st.text_input(
        "Enter calculation",
        placeholder="Example: sqrt(144) + 25 * 3"
    )

    if st.button("Calculate", use_container_width=True):

        try:
            result = calculate(expression)
            st.success(f"Result: {result}")

        except Exception as e:
            st.error(f"Invalid calculation: {e}")


# =====================================================
# KNOWLEDGE SEARCH
# =====================================================

elif page == "📚 Knowledge Search":

    st.title("📚 Knowledge Search")

    topic = st.text_input("Search any topic")

    if st.button("Search Wikipedia"):

        if topic.strip():

            try:
                result = wikipedia.summary(
                    topic,
                    sentences=5
                )

                st.subheader(topic)
                st.write(result)

            except Exception as e:
                st.error(f"Search error: {e}")

    st.divider()

    question = st.text_area("Ask NOVA AI a question")

    if st.button("Ask NOVA"):

        if question.strip():
            st.write(ask_ai(question))


# =====================================================
# NOTES
# =====================================================

elif page == "📝 Notes":

    st.title("📝 Personal Notes")

    title = st.text_input("Note Title")

    note = st.text_area(
        "Write your note",
        height=200
    )

    if st.button("Save Note"):

        if note.strip():

            st.session_state.notes.append({
                "title": title or "Untitled",
                "content": note,
                "date": datetime.now().strftime("%d-%m-%Y %H:%M")
            })

            st.success("Note saved!")
            st.rerun()

    for i, item in enumerate(st.session_state.notes):

        with st.expander(item["title"]):

            st.write(item["content"])
            st.caption(item["date"])

            if st.button("Delete", key=f"note_{i}"):
                st.session_state.notes.pop(i)
                st.rerun()


# =====================================================
# TO-DO MANAGER
# =====================================================

elif page == "✅ To-Do Manager":

    st.title("✅ Daily Task Manager")

    task = st.text_input("Enter a task")

    due = st.date_input("Due Date", value=date.today())

    if st.button("Add Task"):

        if task.strip():

            st.session_state.tasks.append({
                "task": task,
                "due": due,
                "done": False
            })

            st.rerun()

    for i, item in enumerate(st.session_state.tasks):

        col1, col2 = st.columns([5, 1])

        with col1:
            done = st.checkbox(
                f"{item['task']} - {item['due']}",
                value=item["done"],
                key=f"task_{i}"
            )

            st.session_state.tasks[i]["done"] = done

        with col2:
            if st.button("🗑️", key=f"delete_{i}"):
                st.session_state.tasks.pop(i)
                st.rerun()


# =====================================================
# SETTINGS
# =====================================================

elif page == "⚙️ Settings":

    st.title("⚙️ NOVA AI Settings")

    st.subheader("AI Connection")

    if get_client():
        st.success("Gemini API is connected.")
    else:
        st.warning("Gemini API key is not configured.")

    st.markdown("""
    ### How to connect your API

    1. Open Streamlit Community Cloud.
    2. Open your deployed app.
    3. Go to App Settings → Secrets.
    4. Add your Gemini API key:

    ```toml
    GEMINI_API_KEY = "YOUR_API_KEY"
    ```

    5. Save and reload your website.

    Never upload your API key to GitHub.
    """)

    st.divider()

    st.markdown("### About NOVA AI")
    st.write(
        "NOVA AI is your smart personal assistant built with Python and Streamlit."
    )

    st.caption("Version 1.0 | Pink Edition 🌸")
