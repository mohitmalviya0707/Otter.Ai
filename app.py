# import streamlit as st
# import time
# from dotenv import load_dotenv
# from utils.audio_processor import process_input
# from core.transcriber import transcribe_all
# from core.summarizer import summarize, generate_title
# from core.extractor import extract_action_items, extract_key_decisions, extract_questions
# from core.rag_engine import build_rag_chain, ask_question

# load_dotenv()

# # ─── Page Config ────────────────────────────────────────────────────────────────
# st.set_page_config(
#     page_title="AI Video Assistant",
#     page_icon="🎬",
#     layout="wide",
#     initial_sidebar_state="expanded",
# )

# # ─── Custom CSS ─────────────────────────────────────────────────────────────────
# st.markdown("""
# <style>
# @import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=JetBrains+Mono:wght@300;400;500&display=swap');

# /* ── Root Variables ── */
# :root {
#     --bg: #0a0a0f;
#     --surface: #111118;
#     --surface-2: #1a1a25;
#     --border: #2a2a3a;
#     --accent: #7c3aed;
#     --accent-glow: #9f67ff;
#     --accent-2: #06b6d4;
#     --text: #e8e8f0;
#     --text-muted: #7070a0;
#     --success: #10b981;
#     --warning: #f59e0b;
#     --danger: #ef4444;
# }

# /* ── Global Reset ── */
# html, body, [class*="css"] {
#     font-family: 'JetBrains Mono', monospace;
#     background-color: var(--bg) !important;
#     color: var(--text) !important;
# }

# .stApp {
#     background: var(--bg) !important;
# }

# /* Animated grid background */
# .stApp::before {
#     content: '';
#     position: fixed;
#     top: 0; left: 0;
#     width: 100%; height: 100%;
#     background-image:
#         linear-gradient(rgba(124, 58, 237, 0.03) 1px, transparent 1px),
#         linear-gradient(90deg, rgba(124, 58, 237, 0.03) 1px, transparent 1px);
#     background-size: 40px 40px;
#     pointer-events: none;
#     z-index: 0;
# }

# /* ── Sidebar ── */
# [data-testid="stSidebar"] {
#     background: var(--surface) !important;
#     border-right: 1px solid var(--border) !important;
# }

# [data-testid="stSidebar"] * {
#     color: var(--text) !important;
# }

# /* ── Headings ── */
# h1, h2, h3, h4, h5, h6 {
#     font-family: 'Syne', sans-serif !important;
#     color: var(--text) !important;
# }

# /* ── Hero Title ── */
# .hero-title {
#     font-family: 'Syne', sans-serif;
#     font-size: clamp(2rem, 5vw, 3.5rem);
#     font-weight: 800;
#     line-height: 1.1;
#     margin: 0;
#     background: linear-gradient(135deg, #ffffff 0%, var(--accent-glow) 50%, var(--accent-2) 100%);
#     -webkit-background-clip: text;
#     -webkit-text-fill-color: transparent;
#     background-clip: text;
# }

# .hero-sub {
#     font-family: 'JetBrains Mono', monospace;
#     font-size: 0.8rem;
#     color: var(--text-muted);
#     letter-spacing: 0.2em;
#     text-transform: uppercase;
#     margin-top: 0.5rem;
# }

# /* ── Cards ── */
# .card {
#     background: var(--surface);
#     border: 1px solid var(--border);
#     border-radius: 12px;
#     padding: 1.5rem;
#     margin-bottom: 1rem;
#     position: relative;
#     overflow: hidden;
#     transition: border-color 0.2s;
# }

# .card:hover {
#     border-color: var(--accent);
# }

# .card::before {
#     content: '';
#     position: absolute;
#     top: 0; left: 0;
#     width: 3px; height: 100%;
#     background: linear-gradient(180deg, var(--accent), var(--accent-2));
# }

# .card-title {
#     font-family: 'Syne', sans-serif;
#     font-size: 0.7rem;
#     font-weight: 700;
#     letter-spacing: 0.15em;
#     text-transform: uppercase;
#     color: var(--text-muted);
#     margin-bottom: 0.75rem;
#     display: flex;
#     align-items: center;
#     gap: 0.5rem;
# }

# .card-content {
#     font-size: 0.875rem;
#     line-height: 1.7;
#     color: var(--text);
# }

# /* ── Accent Badge ── */
# .badge {
#     display: inline-block;
#     padding: 0.2rem 0.6rem;
#     border-radius: 4px;
#     font-size: 0.65rem;
#     font-weight: 600;
#     letter-spacing: 0.1em;
#     text-transform: uppercase;
# }

# .badge-purple { background: rgba(124,58,237,0.2); color: var(--accent-glow); border: 1px solid rgba(124,58,237,0.3); }
# .badge-cyan   { background: rgba(6,182,212,0.15); color: var(--accent-2);    border: 1px solid rgba(6,182,212,0.3); }
# .badge-green  { background: rgba(16,185,129,0.15); color: var(--success);    border: 1px solid rgba(16,185,129,0.3); }

# /* ── Input & Buttons ── */
# .stTextInput > div > div > input,
# .stSelectbox > div > div {
#     background: var(--surface-2) !important;
#     border: 1px solid var(--border) !important;
#     border-radius: 8px !important;
#     color: var(--text) !important;
#     font-family: 'JetBrains Mono', monospace !important;
# }

# .stTextInput > div > div > input:focus {
#     border-color: var(--accent) !important;
#     box-shadow: 0 0 0 2px rgba(124,58,237,0.2) !important;
# }

# .stButton > button {
#     background: linear-gradient(135deg, var(--accent), #5b21b6) !important;
#     color: white !important;
#     border: none !important;
#     border-radius: 8px !important;
#     font-family: 'Syne', sans-serif !important;
#     font-weight: 700 !important;
#     font-size: 0.875rem !important;
#     letter-spacing: 0.05em !important;
#     padding: 0.6rem 1.5rem !important;
#     transition: all 0.2s !important;
#     text-transform: uppercase !important;
# }

# .stButton > button:hover {
#     transform: translateY(-1px) !important;
#     box-shadow: 0 8px 25px rgba(124,58,237,0.4) !important;
# }

# /* Secondary button */
# .stButton > button[kind="secondary"] {
#     background: var(--surface-2) !important;
#     border: 1px solid var(--border) !important;
# }

# /* ── Progress / Status ── */
# .status-bar {
#     display: flex;
#     align-items: center;
#     gap: 0.75rem;
#     padding: 0.75rem 1rem;
#     background: var(--surface-2);
#     border-radius: 8px;
#     margin: 0.4rem 0;
#     border: 1px solid var(--border);
#     font-size: 0.8rem;
# }

# .status-dot {
#     width: 8px; height: 8px;
#     border-radius: 50%;
#     flex-shrink: 0;
# }

# .dot-active   { background: var(--accent-glow); box-shadow: 0 0 8px var(--accent-glow); animation: pulse 1.5s infinite; }
# .dot-done     { background: var(--success); }
# .dot-pending  { background: var(--border); }

# @keyframes pulse {
#     0%, 100% { opacity: 1; }
#     50%       { opacity: 0.4; }
# }

# /* ── Chat ── */
# .chat-container {
#     background: var(--surface);
#     border: 1px solid var(--border);
#     border-radius: 12px;
#     padding: 1.25rem;
#     max-height: 420px;
#     overflow-y: auto;
#     margin-bottom: 1rem;
# }

# .chat-msg {
#     margin-bottom: 1rem;
#     display: flex;
#     flex-direction: column;
#     gap: 0.2rem;
# }

# .chat-label {
#     font-size: 0.65rem;
#     font-weight: 700;
#     letter-spacing: 0.15em;
#     text-transform: uppercase;
# }

# .chat-bubble {
#     display: inline-block;
#     padding: 0.6rem 1rem;
#     border-radius: 10px;
#     font-size: 0.85rem;
#     line-height: 1.6;
#     max-width: 90%;
# }

# .user-label  { color: var(--accent-glow); }
# .bot-label   { color: var(--accent-2); }

# .user-bubble { background: rgba(124,58,237,0.15); border: 1px solid rgba(124,58,237,0.25); align-self: flex-end; }
# .bot-bubble  { background: rgba(6,182,212,0.1);  border: 1px solid rgba(6,182,212,0.2);   align-self: flex-start; }

# /* ── Divider ── */
# hr {
#     border: none !important;
#     border-top: 1px solid var(--border) !important;
#     margin: 1.5rem 0 !important;
# }

# /* ── Transcript box ── */
# .transcript-box {
#     background: var(--surface-2);
#     border: 1px solid var(--border);
#     border-radius: 8px;
#     padding: 1.25rem;
#     font-size: 0.82rem;
#     line-height: 1.8;
#     max-height: 300px;
#     overflow-y: auto;
#     color: var(--text-muted);
#     white-space: pre-wrap;
#     word-break: break-word;
# }

# /* ── Stale Streamlit elements ── */
# .stProgress > div > div > div { background: var(--accent) !important; }
# .stSpinner > div { border-top-color: var(--accent) !important; }
# [data-testid="stMarkdownContainer"] p { color: var(--text) !important; }
# label { color: var(--text-muted) !important; font-size: 0.8rem !important; }

# /* scrollbar */
# ::-webkit-scrollbar { width: 5px; height: 5px; }
# ::-webkit-scrollbar-track { background: var(--bg); }
# ::-webkit-scrollbar-thumb { background: var(--border); border-radius: 3px; }
# ::-webkit-scrollbar-thumb:hover { background: var(--accent); }
# </style>
# """, unsafe_allow_html=True)

# # ─── Session State Init ──────────────────────────────────────────────────────────
# for key, default in {
#     "result": None,
#     "chat_history": [],
#     "processing": False,
#     "pipeline_done": False,
#     "pipeline_steps": {},
# }.items():
#     if key not in st.session_state:
#         st.session_state[key] = default

# # ─── Helpers ────────────────────────────────────────────────────────────────────
# def step_status(steps: dict, key: str) -> str:
#     s = steps.get(key, "pending")
#     if s == "active":  return "dot-active"
#     if s == "done":    return "dot-done"
#     return "dot-pending"

# def render_step_bar(label: str, key: str, icon: str):
#     css = step_status(st.session_state.pipeline_steps, key)
#     st.markdown(f"""
#     <div class="status-bar">
#         <div class="status-dot {css}"></div>
#         <span>{icon} {label}</span>
#     </div>""", unsafe_allow_html=True)

# # ─── Sidebar ────────────────────────────────────────────────────────────────────
# with st.sidebar:
#     st.markdown('<div class="hero-title" style="font-size:1.6rem">🎬 AI<br>Video</div>', unsafe_allow_html=True)
#     st.markdown('<div class="hero-sub">Meeting Intelligence</div>', unsafe_allow_html=True)
#     st.markdown("---")

#     st.markdown('<span class="badge badge-purple">Input</span>', unsafe_allow_html=True)
#     source = st.text_input("YouTube URL or File Path", placeholder="https://youtube.com/watch?v=... or /path/to/file.mp4")

#     language = st.selectbox("Language", ["english", "hinglish"], index=0)

#     run_btn = st.button("⚡  Analyse", use_container_width=True)

#     if st.session_state.pipeline_done:
#         st.markdown("---")
#         st.markdown('<span class="badge badge-green">Pipeline Status</span>', unsafe_allow_html=True)
#         for step, icon, label in [
#             ("audio",      "🔊", "Audio Processing"),
#             ("transcript", "📝", "Transcription"),
#             ("title",      "🏷️", "Title Generation"),
#             ("summary",    "📋", "Summarisation"),
#             ("extract",    "🔍", "Extraction"),
#             ("rag",        "🧠", "RAG Engine"),
#         ]:
#             render_step_bar(label, step, icon)

# # ─── Main Area ──────────────────────────────────────────────────────────────────
# st.markdown('<div class="hero-title">AI Video Assistant</div>', unsafe_allow_html=True)
# st.markdown('<div class="hero-sub">Transcribe · Summarise · Chat with your meetings</div>', unsafe_allow_html=True)
# st.markdown("---")

# # ── Run Pipeline ────────────────────────────────────────────────────────────────
# if run_btn:
#     if not source.strip():
#         st.error("Please enter a YouTube URL or file path.")
#     else:
#         st.session_state.pipeline_done = False
#         st.session_state.result = None
#         st.session_state.chat_history = []
#         st.session_state.pipeline_steps = {}

#         progress_placeholder = st.empty()

#         def update_step(key, state):
#             st.session_state.pipeline_steps[key] = state

#         try:
#             with progress_placeholder.container():
#                 st.info("⚙️ Pipeline running — see sidebar for live status…")

#             update_step("audio", "active")
#             chunks = process_input(source)
#             update_step("audio", "done")

#             update_step("transcript", "active")
#             transcript = transcribe_all(chunks, language)
#             update_step("transcript", "done")

#             update_step("title", "active")
#             title = generate_title(transcript)
#             update_step("title", "done")

#             update_step("summary", "active")
#             summary = summarize(transcript)
#             update_step("summary", "done")

#             update_step("extract", "active")
#             action_items  = extract_action_items(transcript)
#             decisions     = extract_key_decisions(transcript)
#             questions     = extract_questions(transcript)
#             update_step("extract", "done")

#             update_step("rag", "active")
#             rag_chain = build_rag_chain(transcript)
#             update_step("rag", "done")

#             st.session_state.result = {
#                 "title": title,
#                 "transcript": transcript,
#                 "summary": summary,
#                 "action_items": action_items,
#                 "key_decisions": decisions,
#                 "open_questions": questions,
#                 "rag_chain": rag_chain,
#             }
#             st.session_state.pipeline_done = True
#             progress_placeholder.success("✅ Analysis complete!")
#             time.sleep(0.5)
#             progress_placeholder.empty()
#             st.rerun()

#         except Exception as e:
#             for k in ["audio","transcript","title","summary","extract","rag"]:
#                 if st.session_state.pipeline_steps.get(k) == "active":
#                     st.session_state.pipeline_steps[k] = "pending"
#             progress_placeholder.error(f"❌ Error: {e}")

# # ── Results ──────────────────────────────────────────────────────────────────────
# if st.session_state.result:
#     r = st.session_state.result

#     # Title banner
#     st.markdown(f"""
#     <div class="card">
#         <div class="card-title">📌 Session Title</div>
#         <div style="font-family:'Syne',sans-serif;font-size:1.4rem;font-weight:700;color:var(--text)">
#             {r['title']}
#         </div>
#     </div>""", unsafe_allow_html=True)

#     # Top row: summary + transcript
#     col1, col2 = st.columns([3, 2], gap="medium")

#     with col1:
#         st.markdown(f"""
#         <div class="card">
#             <div class="card-title">📋 Summary</div>
#             <div class="card-content">{r['summary']}</div>
#         </div>""", unsafe_allow_html=True)

#     with col2:
#         with st.expander("📝 Full Transcript", expanded=False):
#             st.markdown(f'<div class="transcript-box">{r["transcript"]}</div>', unsafe_allow_html=True)

#     # Second row: action items | decisions | questions
#     c1, c2, c3 = st.columns(3, gap="medium")

#     with c1:
#         st.markdown(f"""
#         <div class="card">
#             <div class="card-title">✅ Action Items</div>
#             <div class="card-content">{r['action_items']}</div>
#         </div>""", unsafe_allow_html=True)

#     with c2:
#         st.markdown(f"""
#         <div class="card">
#             <div class="card-title">🔑 Key Decisions</div>
#             <div class="card-content">{r['key_decisions']}</div>
#         </div>""", unsafe_allow_html=True)

#     with c3:
#         st.markdown(f"""
#         <div class="card">
#             <div class="card-title">❓ Open Questions</div>
#             <div class="card-content">{r['open_questions']}</div>
#         </div>""", unsafe_allow_html=True)

#     st.markdown("---")

#     # ── RAG Chat ──────────────────────────────────────────────────────────────
#     st.markdown('<div style="font-family:\'Syne\',sans-serif;font-size:1.2rem;font-weight:700;margin-bottom:1rem">💬 Chat with your Meeting</div>', unsafe_allow_html=True)

#     # Chat history display
#     if st.session_state.chat_history:
#         chat_html = '<div class="chat-container">'
#         for msg in st.session_state.chat_history:
#             if msg["role"] == "user":
#                 chat_html += f"""
#                 <div class="chat-msg" style="align-items:flex-end">
#                     <span class="chat-label user-label">You</span>
#                     <div class="chat-bubble user-bubble">{msg['content']}</div>
#                 </div>"""
#             else:
#                 chat_html += f"""
#                 <div class="chat-msg" style="align-items:flex-start">
#                     <span class="chat-label bot-label">🤖 Assistant</span>
#                     <div class="chat-bubble bot-bubble">{msg['content']}</div>
#                 </div>"""
#         chat_html += '</div>'
#         st.markdown(chat_html, unsafe_allow_html=True)
#     else:
#         st.markdown("""
#         <div class="card" style="text-align:center;padding:2rem">
#             <div style="font-size:2rem;margin-bottom:0.5rem">💬</div>
#             <div style="color:var(--text-muted);font-size:0.85rem">Ask anything about your meeting transcript</div>
#         </div>""", unsafe_allow_html=True)

#     # Chat input
#     chat_col1, chat_col2 = st.columns([5, 1], gap="small")
#     with chat_col1:
#         user_input = st.text_input("Your question", placeholder="What were the main decisions made?", label_visibility="collapsed")
#     with chat_col2:
#         send_btn = st.button("Send →", use_container_width=True)

#     if send_btn and user_input.strip():
#         with st.spinner("Thinking…"):
#             answer = ask_question(r["rag_chain"], user_input.strip())
#         st.session_state.chat_history.append({"role": "user",      "content": user_input.strip()})
#         st.session_state.chat_history.append({"role": "assistant", "content": answer})
#         st.rerun()

#     if st.session_state.chat_history:
#         if st.button("🗑️ Clear Chat", type="secondary"):
#             st.session_state.chat_history = []
#             st.rerun()

# else:
#     # Empty state
#     st.markdown("""
#     <div style="display:flex;flex-direction:column;align-items:center;justify-content:center;padding:5rem 2rem;text-align:center">
#         <div style="font-size:4rem;margin-bottom:1rem">🎬</div>
#         <div style="font-family:'Syne',sans-serif;font-size:1.5rem;font-weight:700;color:var(--text);margin-bottom:0.5rem">
#             Ready to Analyse
#         </div>
#         <div style="color:var(--text-muted);font-size:0.85rem;max-width:380px;line-height:1.7">
#             Paste a YouTube URL or local file path in the sidebar, choose your language, and hit <strong>Analyse</strong> to get started.
#         </div>
#         <div style="margin-top:2rem;display:flex;gap:1rem;flex-wrap:wrap;justify-content:center">
#             <span class="badge badge-purple">Transcription</span>
#             <span class="badge badge-cyan">Summarisation</span>
#             <span class="badge badge-green">RAG Chat</span>
#         </div>
#     </div>""", unsafe_allow_html=True)




"""
AI Video Assistant — Professional Corporate Edition
=====================================================
Clean, light theme with enterprise-grade usability.
All pipeline logic unchanged — only UI/UX modernised.
"""

import html
import os
import re
import time
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

# ── Lazy imports ────────────────────────────────────────────────────────────
try:
    from utils.audio_processor import process_input
    from core.transcriber import transcribe_all
    from core.summarizer import summarize, generate_title
    from core.extractor import (
        extract_action_items,
        extract_key_decisions,
        extract_questions,
    )
    from core.rag_engine import build_rag_chain, ask_question
except ImportError as _import_err:
    st.error(
        f"⚠️ Missing dependency: {_import_err}. "
        "Run `pip install -r requirements.txt` and restart."
    )
    st.stop()

load_dotenv()

# ════════════════════════════════════════════════════════════════════════════
# CONSTANTS
# ════════════════════════════════════════════════════════════════════════════
MAX_CHAT_TURNS = 40
YOUTUBE_RE = re.compile(
    r"^(https?://)?(www\.)?(youtube\.com/watch\?v=|youtu\.be/)[\w\-]{11}"
)
PIPELINE_STEPS = [
    ("audio",      "🔊", "Audio Processing"),
    ("transcript", "📝", "Transcription"),
    ("title",      "🏷️",  "Title Generation"),
    ("summary",    "📋", "Summarisation"),
    ("extract",    "🔍", "Extraction"),
    ("rag",        "🧠", "RAG Engine"),
]

# ════════════════════════════════════════════════════════════════════════════
# PAGE CONFIG
# ════════════════════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="AI Video Assistant | Professional",
    page_icon="🎥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ════════════════════════════════════════════════════════════════════════════
# PROFESSIONAL DESIGN SYSTEM (Light theme, clean, corporate)
# ════════════════════════════════════════════════════════════════════════════
DESIGN_CSS = """
<style>
/* ── Fonts ───────────────────────────────────────────────────────────────── */
@import url('https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,300;14..32,400;14..32,500;14..32,600;14..32,700&display=swap');

* {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
}

/* ── Global tokens ───────────────────────────────────────────────────────── */
:root {
    --bg:            #f9fafb;
    --surface:       #ffffff;
    --surface-hover: #f3f4f6;
    --border:        #e5e7eb;
    --border-dark:   #d1d5db;
    --primary:       #2563eb;
    --primary-dark:  #1d4ed8;
    --primary-light: #eff6ff;
    --success:       #10b981;
    --success-light: #ecfdf5;
    --warning:       #f59e0b;
    --warning-light: #fffbeb;
    --error:         #ef4444;
    --error-light:   #fef2f2;
    --text:          #1f2937;
    --text-muted:    #6b7280;
    --text-light:    #9ca3af;
    --radius:        12px;
    --radius-sm:     8px;
    --shadow-sm:     0 1px 2px 0 rgba(0, 0, 0, 0.05);
    --shadow:        0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
    --shadow-lg:     0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
    --transition:    0.2s ease;
}

html, body, [class*="css"] {
    background: var(--bg) !important;
    color: var(--text) !important;
}

.stApp {
    background: var(--bg) !important;
}

/* ── Sidebar ────────────────────────────────────────────────────────────── */
[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border) !important;
    box-shadow: var(--shadow-sm);
}

[data-testid="stSidebar"] * {
    color: var(--text) !important;
}

/* ── Typography ─────────────────────────────────────────────────────────── */
h1, h2, h3, h4, h5, h6 {
    font-weight: 600 !important;
    letter-spacing: -0.01em;
    color: var(--text) !important;
}

.hero-title {
    font-size: 2rem;
    font-weight: 700;
    background: linear-gradient(135deg, var(--primary) 0%, #3b82f6 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.25rem;
}

.hero-sub {
    font-size: 0.85rem;
    color: var(--text-muted);
    border-left: 3px solid var(--primary);
    padding-left: 0.75rem;
    margin-top: 0.5rem;
}

/* ── Cards ──────────────────────────────────────────────────────────────── */
.card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1.25rem;
    margin-bottom: 1rem;
    box-shadow: var(--shadow-sm);
    transition: all var(--transition);
}

.card:hover {
    box-shadow: var(--shadow);
    border-color: var(--border-dark);
}

.card-label {
    font-size: 0.7rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--primary);
    margin-bottom: 0.75rem;
    display: flex;
    align-items: center;
    gap: 0.4rem;
}

.card-body {
    font-size: 0.9rem;
    line-height: 1.5;
    color: var(--text);
}

/* ── Badges ─────────────────────────────────────────────────────────────── */
.badge {
    display: inline-flex;
    align-items: center;
    gap: 0.3rem;
    padding: 0.2rem 0.7rem;
    border-radius: 40px;
    font-size: 0.7rem;
    font-weight: 500;
    background: var(--primary-light);
    color: var(--primary-dark);
}

.badge-success {
    background: var(--success-light);
    color: var(--success);
}

.badge-warning {
    background: var(--warning-light);
    color: var(--warning);
}

.badge-error {
    background: var(--error-light);
    color: var(--error);
}

/* ── Pipeline step bar ─────────────────────────────────────────────────── */
.step-bar {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    padding: 0.6rem 0.8rem;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius-sm);
    margin: 0.3rem 0;
    font-size: 0.8rem;
    transition: all 0.1s;
}

.step-bar.done {
    background: var(--success-light);
    border-color: var(--success);
    color: var(--success);
}

.step-bar.error {
    background: var(--error-light);
    border-color: var(--error);
    color: var(--error);
}

.step-bar.active {
    border-left: 3px solid var(--primary);
    background: var(--primary-light);
}

.step-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: var(--border-dark);
}

.step-dot.done {
    background: var(--success);
}

.step-dot.error {
    background: var(--error);
}

.step-dot.active {
    background: var(--primary);
    box-shadow: 0 0 0 2px var(--primary-light);
    animation: pulse 1.5s infinite;
}

@keyframes pulse {
    0% { opacity: 0.6; transform: scale(1); }
    50% { opacity: 1; transform: scale(1.2); }
    100% { opacity: 0.6; transform: scale(1); }
}

/* ── Inputs ────────────────────────────────────────────────────────────── */
.stTextInput > div > div > input,
.stSelectbox > div > div,
.stTextArea > div > div > textarea {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-sm) !important;
    padding: 0.5rem 0.75rem !important;
    font-size: 0.85rem !important;
    transition: var(--transition);
}

.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: var(--primary) !important;
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1) !important;
    outline: none;
}

/* ── Buttons ───────────────────────────────────────────────────────────── */
.stButton > button {
    background: var(--primary) !important;
    color: white !important;
    border: none !important;
    border-radius: var(--radius-sm) !important;
    font-weight: 500 !important;
    font-size: 0.8rem !important;
    padding: 0.5rem 1rem !important;
    transition: all var(--transition) !important;
    box-shadow: var(--shadow-sm);
}

.stButton > button:hover {
    background: var(--primary-dark) !important;
    transform: translateY(-1px);
    box-shadow: var(--shadow);
}

.stButton > button:active {
    transform: translateY(0);
}

/* Secondary button */
.stButton > button[kind="secondary"] {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    color: var(--text-muted) !important;
    box-shadow: none;
}

.stButton > button[kind="secondary"]:hover {
    background: var(--surface-hover) !important;
    border-color: var(--border-dark);
    color: var(--text);
    transform: none;
}

/* ── Chat interface ────────────────────────────────────────────────────── */
.chat-wrap {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1rem;
    max-height: 400px;
    overflow-y: auto;
    margin-bottom: 1rem;
}

.chat-msg {
    margin-bottom: 1rem;
    display: flex;
    flex-direction: column;
}

.chat-who {
    font-size: 0.65rem;
    font-weight: 600;
    margin-bottom: 0.2rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

.chat-who.user {
    color: var(--primary);
}

.chat-who.bot {
    color: var(--success);
}

.chat-bubble {
    display: inline-block;
    max-width: 85%;
    padding: 0.6rem 1rem;
    border-radius: 1rem;
    font-size: 0.85rem;
    line-height: 1.4;
    word-wrap: break-word;
}

.chat-bubble.user {
    background: var(--primary-light);
    border: 1px solid var(--border);
    align-self: flex-end;
    border-bottom-right-radius: 0.25rem;
}

.chat-bubble.bot {
    background: var(--surface-hover);
    border: 1px solid var(--border);
    align-self: flex-start;
    border-bottom-left-radius: 0.25rem;
}

/* ── Transcript box ────────────────────────────────────────────────────── */
.transcript-box {
    background: var(--surface-hover);
    border: 1px solid var(--border);
    border-radius: var(--radius-sm);
    padding: 1rem;
    font-size: 0.8rem;
    line-height: 1.6;
    max-height: 320px;
    overflow-y: auto;
    font-family: monospace;
    white-space: pre-wrap;
}

/* ── Title banner (professional) ───────────────────────────────────────── */
.title-banner {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1rem 1.5rem;
    margin-bottom: 1.5rem;
    box-shadow: var(--shadow-sm);
    border-left: 4px solid var(--primary);
}

.title-banner-label {
    font-size: 0.7rem;
    font-weight: 600;
    text-transform: uppercase;
    color: var(--primary);
    margin-bottom: 0.25rem;
}

.title-banner-text {
    font-size: 1.25rem;
    font-weight: 600;
    color: var(--text);
}

/* ── Empty state ───────────────────────────────────────────────────────── */
.empty-state {
    text-align: center;
    padding: 3rem 1rem;
    background: var(--surface);
    border-radius: var(--radius);
    border: 1px solid var(--border);
}

.empty-icon {
    font-size: 3rem;
    margin-bottom: 1rem;
}

.empty-title {
    font-size: 1.25rem;
    font-weight: 600;
    margin-bottom: 0.5rem;
}

.empty-desc {
    color: var(--text-muted);
    font-size: 0.85rem;
    max-width: 400px;
    margin: 0 auto;
}

/* ── Alerts / notifications ────────────────────────────────────────────── */
.notify {
    padding: 0.75rem 1rem;
    border-radius: var(--radius-sm);
    font-size: 0.85rem;
    margin-bottom: 1rem;
    border: 1px solid transparent;
}

.notify.success {
    background: var(--success-light);
    border-color: var(--success);
    color: var(--success);
}

.notify.warning {
    background: var(--warning-light);
    border-color: var(--warning);
    color: var(--warning);
}

.notify.error {
    background: var(--error-light);
    border-color: var(--error);
    color: var(--error);
}

/* ── Expander ──────────────────────────────────────────────────────────── */
[data-testid="stExpander"] {
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-sm) !important;
    background: var(--surface) !important;
}

[data-testid="stExpander"] summary {
    font-weight: 500;
}

/* ── Divider ───────────────────────────────────────────────────────────── */
hr {
    border: none;
    border-top: 1px solid var(--border);
    margin: 1.5rem 0;
}

/* ── Scrollbar (clean) ─────────────────────────────────────────────────── */
::-webkit-scrollbar {
    width: 6px;
    height: 6px;
}

::-webkit-scrollbar-track {
    background: var(--surface-hover);
}

::-webkit-scrollbar-thumb {
    background: var(--border-dark);
    border-radius: 3px;
}

::-webkit-scrollbar-thumb:hover {
    background: var(--text-muted);
}
</style>
"""

st.markdown(DESIGN_CSS, unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════════════════
# SECURITY HELPERS (unchanged)
# ════════════════════════════════════════════════════════════════════════════
def safe(text: str) -> str:
    return html.escape(str(text or ""))

def validate_source(src: str) -> tuple[bool, str]:
    src = src.strip()
    if not src:
        return False, "Please enter a YouTube URL or file path."
    if src.startswith("http"):
        if not YOUTUBE_RE.match(src):
            return False, "URL doesn't look like a valid YouTube link."
        return True, ""
    p = Path(src)
    if not p.exists():
        return False, f"File not found: {src}"
    if p.suffix.lower() not in {".mp4", ".mkv", ".mov", ".avi", ".mp3", ".wav", ".m4a", ".webm"}:
        return False, f"Unsupported file type: {p.suffix}"
    return True, ""

# ════════════════════════════════════════════════════════════════════════════
# SESSION STATE (defensive)
# ════════════════════════════════════════════════════════════════════════════
_DEFAULTS = {
    "result": None,
    "chat_history": [],
    "processing": False,
    "pipeline_done": False,
    "pipeline_steps": {},
    "pipeline_error": None,
}

for _k, _v in _DEFAULTS.items():
    if _k not in st.session_state:
        st.session_state[_k] = _v

# ════════════════════════════════════════════════════════════════════════════
# ENV CHECK (optional)
# ════════════════════════════════════════════════════════════════════════════
_REQUIRED_VARS = []  # Add your keys here if needed
_missing = [v for v in _REQUIRED_VARS if not os.getenv(v)]
if _missing:
    st.markdown(
        f'<div class="notify warning">⚠️ Missing env vars: <code>{"</code>, <code>".join(_missing)}</code>. '
        "Check your <code>.env</code> file.</div>",
        unsafe_allow_html=True,
    )

# ════════════════════════════════════════════════════════════════════════════
# PIPELINE (unchanged logic)
# ════════════════════════════════════════════════════════════════════════════
def _set_step(key: str, state: str):
    st.session_state.pipeline_steps[key] = state

def run_pipeline(source: str, language: str):
    st.session_state.pipeline_done = False
    st.session_state.result = None
    st.session_state.chat_history = []
    st.session_state.pipeline_steps = {k: "pending" for k, *_ in PIPELINE_STEPS}
    st.session_state.pipeline_error = None

    try:
        _set_step("audio", "active")
        chunks = process_input(source)
        _set_step("audio", "done")

        _set_step("transcript", "active")
        transcript = transcribe_all(chunks, language)
        _set_step("transcript", "done")

        _set_step("title", "active")
        title = generate_title(transcript)
        _set_step("title", "done")

        _set_step("summary", "active")
        summary = summarize(transcript)
        _set_step("summary", "done")

        _set_step("extract", "active")
        action_items = extract_action_items(transcript)
        decisions = extract_key_decisions(transcript)
        questions = extract_questions(transcript)
        _set_step("extract", "done")

        _set_step("rag", "active")
        rag_chain = build_rag_chain(transcript)
        _set_step("rag", "done")

        st.session_state.result = {
            "title": safe(title),
            "transcript": safe(transcript),
            "summary": safe(summary),
            "action_items": safe(action_items),
            "key_decisions": safe(decisions),
            "open_questions": safe(questions),
            "rag_chain": rag_chain,
        }
        st.session_state.pipeline_done = True

    except Exception as exc:
        for k in st.session_state.pipeline_steps:
            if st.session_state.pipeline_steps[k] == "active":
                st.session_state.pipeline_steps[k] = "error"
        st.session_state.pipeline_error = str(exc)
        raise

def _step_css(state: str) -> tuple[str, str]:
    m = {
        "done": ("done", "done"),
        "active": ("active", "active"),
        "error": ("error", "error"),
    }
    return m.get(state, ("", ""))

# ════════════════════════════════════════════════════════════════════════════
# SIDEBAR (professional layout)
# ════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown(
        """
        <div style="padding: 1rem 0.5rem 1rem 0.5rem;">
            <div style="font-size: 1.4rem; font-weight: 700; background: linear-gradient(135deg, #2563eb, #3b82f6); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
                AI Video Assistant
            </div>
            <div style="font-size: 0.7rem; color: #6b7280; margin-top: 0.25rem;">Professional Edition</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("---")

    st.markdown('<span class="badge">📥 Source</span>', unsafe_allow_html=True)
    source_raw = st.text_input(
        "YouTube URL or File Path",
        placeholder="https://youtube.com/watch?v=... or /path/to/file.mp4",
        key="source_input",
        label_visibility="collapsed",
    )

    language = st.selectbox("Language", ["english", "hinglish"], index=0)
    run_btn = st.button("🚀 Analyse", use_container_width=True)

    if st.session_state.pipeline_steps:
        st.markdown("---")
        st.markdown('<span class="badge">📊 Pipeline Status</span>', unsafe_allow_html=True)
        steps_html = ""
        for key, icon, label in PIPELINE_STEPS:
            state = st.session_state.pipeline_steps.get(key, "pending")
            bar_cls, dot_cls = _step_css(state)
            state_icon = {"done": "✓", "error": "✗", "active": "…"}.get(state, "○")
            steps_html += (
                f'<div class="step-bar {bar_cls}">'
                f'<div class="step-dot {dot_cls}"></div>'
                f"{icon} {label} "
                f'<span style="margin-left:auto; font-size:0.7rem;">{state_icon}</span>'
                f"</div>"
            )
        st.markdown(steps_html, unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════════════════
# MAIN CONTENT AREA
# ════════════════════════════════════════════════════════════════════════════
st.markdown(
    '<div class="hero-title">Video Intelligence Dashboard</div>'
    '<div class="hero-sub">Transcribe · Summarise · Ask questions — powered by AI</div>',
    unsafe_allow_html=True,
)
st.markdown("---")

# ── Run pipeline ──────────────────────────────────────────────────────────────
if run_btn:
    ok, err = validate_source(source_raw or "")
    if not ok:
        st.markdown(f'<div class="notify error">❌ {safe(err)}</div>', unsafe_allow_html=True)
    else:
        ph = st.empty()
        ph.markdown('<div class="notify warning">⚙️ Pipeline is running — see sidebar for live status.</div>', unsafe_allow_html=True)
        try:
            run_pipeline(source_raw.strip(), language)
            ph.markdown('<div class="notify success">✅ Analysis complete! Results below.</div>', unsafe_allow_html=True)
            time.sleep(0.8)
            ph.empty()
        except Exception as exc:
            ph.markdown(f'<div class="notify error">❌ Pipeline failed: {safe(str(exc))}</div>', unsafe_allow_html=True)
        finally:
            st.rerun()

# ── Display results ───────────────────────────────────────────────────────────
if st.session_state.result:
    r = st.session_state.result

    # Title banner
    st.markdown(
        f'<div class="title-banner">'
        f'<div class="title-banner-label">📌 Meeting Title</div>'
        f'<div class="title-banner-text">{r["title"]}</div>'
        f"</div>",
        unsafe_allow_html=True,
    )

    # Summary + Transcript
    col_sum, col_trn = st.columns([3, 2], gap="medium")
    with col_sum:
        st.markdown(
            f'<div class="card">'
            f'<div class="card-label">📋 Executive Summary</div>'
            f'<div class="card-body">{r["summary"]}</div>'
            f"</div>",
            unsafe_allow_html=True,
        )
    with col_trn:
        with st.expander("📄 Full Transcript", expanded=False):
            st.markdown(f'<div class="transcript-box">{r["transcript"]}</div>', unsafe_allow_html=True)

    # Three cards: Action Items, Decisions, Questions
    c1, c2, c3 = st.columns(3, gap="medium")
    with c1:
        st.markdown(
            f'<div class="card">'
            f'<div class="card-label">✅ Action Items</div>'
            f'<div class="card-body">{r["action_items"]}</div>'
            f"</div>",
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f'<div class="card">'
            f'<div class="card-label">🔑 Key Decisions</div>'
            f'<div class="card-body">{r["key_decisions"]}</div>'
            f"</div>",
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            f'<div class="card">'
            f'<div class="card-label">❓ Open Questions</div>'
            f'<div class="card-body">{r["open_questions"]}</div>'
            f"</div>",
            unsafe_allow_html=True,
        )

    st.markdown("---")
    st.markdown('<div style="font-size:1.1rem; font-weight:600; margin-bottom:1rem;">💬 Ask Questions (RAG Chat)</div>', unsafe_allow_html=True)

    # Chat history display
    history = st.session_state.chat_history
    if history:
        msgs_html = '<div class="chat-wrap">'
        for msg in history:
            role = msg["role"]
            who = "You" if role == "user" else "Assistant"
            label_cls = "user" if role == "user" else "bot"
            content_safe = safe(msg["content"])
            align = "flex-end" if role == "user" else "flex-start"
            msgs_html += (
                f'<div class="chat-msg" style="align-items: {align};">'
                f'<span class="chat-who {label_cls}">{who}</span>'
                f'<div class="chat-bubble {label_cls}">{content_safe}</div>'
                f"</div>"
            )
        msgs_html += "</div>"
        st.markdown(msgs_html, unsafe_allow_html=True)
    else:
        st.markdown(
            '<div class="empty-state" style="padding:1.5rem;">'
            '<div style="font-size:2rem;">💬</div>'
            '<div style="color: var(--text-muted); font-size:0.85rem;">Ask a question about the meeting transcript</div>'
            "</div>",
            unsafe_allow_html=True,
        )

    # Chat input row
    q_col, s_col = st.columns([5, 1], gap="small")
    with q_col:
        user_q = st.text_input(
            "Your question", placeholder="e.g., What were the main decisions?", label_visibility="collapsed", key="chat_input"
        )
    with s_col:
        send = st.button("Send", use_container_width=True)

    if send and user_q.strip():
        if len(history) >= MAX_CHAT_TURNS * 2:
            st.markdown(f'<div class="notify warning">Chat history limited to {MAX_CHAT_TURNS} turns. Clear to continue.</div>', unsafe_allow_html=True)
        else:
            with st.spinner("Thinking..."):
                try:
                    answer = ask_question(r["rag_chain"], user_q.strip())
                except Exception as exc:
                    answer = f"⚠️ Error: {exc}"
            st.session_state.chat_history.append({"role": "user", "content": user_q.strip()})
            st.session_state.chat_history.append({"role": "assistant", "content": answer})
            st.rerun()

    if history:
        if st.button("🗑️ Clear chat history", type="secondary"):
            st.session_state.chat_history = []
            st.rerun()

# ── Empty state before any analysis ───────────────────────────────────────────
else:
    st.markdown(
        '<div class="empty-state">'
        '<div class="empty-icon">🎥</div>'
        '<div class="empty-title">Ready to analyse a video</div>'
        '<div class="empty-desc">Provide a YouTube URL or a local media file path in the sidebar, then click <strong>Analyse</strong>.</div>'
        '<div style="margin-top: 1rem; display: flex; gap: 0.5rem; justify-content: center;">'
        '<span class="badge">Transcription</span>'
        '<span class="badge">Summarisation</span>'
        '<span class="badge">RAG Chat</span>'
        '</div>'
        '</div>',
        unsafe_allow_html=True,
    )