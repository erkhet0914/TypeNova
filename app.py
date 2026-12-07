
import streamlit as st
import random
import time

st.set_page_config(
    page_title="TypeNova | Typing Arena",
    page_icon="⚡",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: #080e1c;
    color: #e5efff;
    font-family: Inter, sans-serif;
}
.block-container {
    max-width: 1100px;
    padding-top: 2rem;
}
h1, h2, h3 {color: #e5efff;}
.brand {
    color: #4ba3ff;
    font-size: 38px;
    font-weight: 800;
    letter-spacing: -2px;
}
.subtitle {
    color: #8295b5;
    margin-bottom: 30px;
}
.panel {
    background: #101c31;
    border: 1px solid #203656;
    padding: 24px;
    border-radius: 16px;
    margin: 15px 0;
}
.wordbox {
    background: #101c31;
    border: 1px solid #203656;
    border-radius: 16px;
    padding: 30px;
    font-size: 24px;
    line-height: 2;
    color: #8295b5;
}
.stat {
    background: #101c31;
    border: 1px solid #203656;
    border-radius: 14px;
    padding: 18px;
    text-align: center;
}
.stat-label {
    color: #8295b5;
    font-size: 13px;
}
.stat-value {
    color: #4ba3ff;
    font-size: 30px;
    font-weight: 800;
}
.stButton button {
    background: #2478e5;
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    width: 100%;
}
.stButton button:hover {
    background: #4095ff;
    color: white;
}
footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

WORDS = {
    "English": """
    computer keyboard monitor technology programming developer
    practice improve accuracy speed challenge progress amazing
    future learning science creative powerful experience design
    gaming internet software application professional adventure
    success achievement focus discipline consistency knowledge
    explore discover create build develop imagine intelligent
    """.split(),

    "Mongolian": """
    монгол хэл бичиг ном сургууль мэдлэг боловсрол ирээдүй
    компьютер гар дэлгэц технологи программ хөгжүүлэлт
    суралцах дадлага амжилт хурд нарийвчлал туршлага
    бүтээлч хөгжил шинжлэх ухаан сонирхол чадвар
    зорилго хичээл зүтгэл тууштай байдал боломж
    """.split()
}

if "history" not in st.session_state:
    st.session_state.history = []

if "target" not in st.session_state:
    st.session_state.target = []

if "started" not in st.session_state:
    st.session_state.started = None

if "finished" not in st.session_state:
    st.session_state.finished = False

if "typed" not in st.session_state:
    st.session_state.typed = ""

st.markdown('<div class="brand">⚡ TypeNova</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">ENTER THE ARENA. TEST YOUR SPEED. BREAK YOUR RECORD.</div>', unsafe_allow_html=True)

st.divider()

left, right = st.columns(2)

with left:
    language = st.selectbox("🌍 LANGUAGE", ["English", "Mongolian"])

with right:
    duration = st.select_slider(
        "⏱️ TEST DURATION",
        options=[15, 30, 60, 120],
        value=60
    )

def reset():
    st.session_state.target = random.choices(
        WORDS[language], k=120
    )
    st.session_state.started = None
    st.session_state.finished = False
    st.session_state.typed = ""

if not st.session_state.target:
    reset()

if st.button("↻ NEW TEST"):
    reset()
    st.rerun()

st.markdown("### YOUR CHALLENGE")

st.markdown(
    f'<div class="wordbox">{" ".join(st.session_state.target[:60])}</div>',
    unsafe_allow_html=True
)

typed = st.text_area(
    "⌨️ START TYPING",
    value=st.session_state.typed,
    height=120,
    placeholder="Type the words shown above..."
)

if typed != st.session_state.typed:
    st.session_state.typed = typed

if typed and st.session_state.started is None:
    st.session_state.started = time.time()

elapsed = 0
remaining = duration

if st.session_state.started is not None:
    elapsed = time.time() - st.session_state.started
    remaining = max(0, duration - int(elapsed))

words = typed.split()

correct = sum(
    1 for i, word in enumerate(words)
    if i < len(st.session_state.target)
    and word == st.session_state.target[i]
)

wpm = round(correct / max(elapsed / 60, 1/60))
accuracy = round(correct / max(len(words), 1) * 100)

a, b, c = st.columns(3)

with a:
    st.markdown(
        f'<div class="stat"><div class="stat-label">SPEED</div><div class="stat-value">{wpm} WPM</div></div>',
        unsafe_allow_html=True
    )

with b:
    st.markdown(
        f'<div class="stat"><div class="stat-label">ACCURACY</div><div class="stat-value">{accuracy}%</div></div>',
        unsafe_allow_html=True
    )

with c:
    st.markdown(
        f'<div class="stat"><div class="stat-label">TIME LEFT</div><div class="stat-value">{remaining}s</div></div>',
        unsafe_allow_html=True
    )

if st.session_state.started is not None and remaining <= 0 and not st.session_state.finished:
    st.session_state.finished = True
    st.session_state.history.append({
        "WPM": wpm,
        "Accuracy": accuracy,
        "Language": language
    })
    st.rerun()

if st.session_state.finished:
    st.success("🏆 CHALLENGE COMPLETE!")
    st.metric("Final speed", f"{wpm} WPM")
    st.metric("Final accuracy", f"{accuracy}%")

    if st.button("PLAY AGAIN"):
        reset()
        st.rerun()

if st.session_state.history:
    st.divider()
    st.subheader("🏆 YOUR RECENT RECORDS")
    st.dataframe(
        st.session_state.history,
        use_container_width=True
    )

st.divider()
st.caption("TYPENOVA © 2026 | BUILT FOR SPEED.")
