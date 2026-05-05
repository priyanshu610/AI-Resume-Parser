import streamlit as st
import re
import os
from parser import analyze_resume

st.set_page_config(
    page_title="ResumeAI — Know Your Worth",
    page_icon="✦",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700;800&family=DM+Sans:ital,opsz,wght@0,9..40,300;0,9..40,400;0,9..40,500;1,9..40,300&display=swap');

:root {
    --bg:        #0a0a0a;
    --surface:   #111111;
    --surface2:  #1a1a1a;
    --border:    rgba(255,255,255,0.07);
    --border-hi: rgba(255,255,255,0.14);
    --text-1:    #f0f0f0;
    --text-2:    #888888;
    --text-3:    #444444;
    --accent:    #b8ff57;
    --accent-dim:#7eb83a22;
    --red:       #ff5f5f;
    --blue:      #5faaff;
    --amber:     #ffb347;
    --green:     #57ff9a;
}

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [class*="css"], .stApp {
    font-family: 'DM Sans', sans-serif;
    background: var(--bg);
    color: var(--text-1);
}

.block-container {
    padding: 0 !important;
    max-width: 100% !important;
}

/* ─── NOISE TEXTURE ─────────────────────────────────── */
.stApp::before {
    content: '';
    position: fixed;
    inset: 0;
    background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noise)' opacity='0.03'/%3E%3C/svg%3E");
    pointer-events: none;
    z-index: 0;
    opacity: 0.4;
}

/* ─── HERO ───────────────────────────────────────────── */
.hero-wrap {
    position: relative;
    padding: 6rem 7rem 5rem 7rem;
    background: var(--bg);
    overflow: hidden;
}

.hero-wrap::before {
    content: '';
    position: absolute;
    top: -120px; left: 50%;
    transform: translateX(-50%);
    width: 800px; height: 500px;
    background: radial-gradient(ellipse at center, #b8ff5712 0%, transparent 65%);
    pointer-events: none;
}

.hero-wrap::after {
    content: '';
    position: absolute;
    bottom: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, var(--border-hi), transparent);
}

.hero-tag {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    background: var(--surface);
    border: 1px solid var(--border-hi);
    border-radius: 100px;
    padding: 0.35rem 1rem 0.35rem 0.6rem;
    margin-bottom: 2.5rem;
    width: fit-content;
}

.hero-tag-dot {
    width: 6px; height: 6px;
    background: var(--accent);
    border-radius: 50%;
    box-shadow: 0 0 8px var(--accent);
    animation: glow-pulse 2.5s ease-in-out infinite;
}

@keyframes glow-pulse {
    0%, 100% { box-shadow: 0 0 8px var(--accent); opacity: 1; }
    50% { box-shadow: 0 0 20px var(--accent); opacity: 0.7; }
}

.hero-tag-text {
    font-size: 0.72rem;
    font-weight: 500;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--text-2);
}

.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: clamp(3.2rem, 6.5vw, 6rem);
    font-weight: 800;
    line-height: 1.0;
    letter-spacing: -0.03em;
    color: var(--text-1);
    margin-bottom: 1.5rem;
}

.hero-title span {
    background: linear-gradient(135deg, var(--accent) 0%, #e0ff9a 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.hero-sub {
    font-size: 1.05rem;
    font-weight: 300;
    color: var(--text-2);
    max-width: 440px;
    line-height: 1.75;
    margin-bottom: 3.5rem;
}

.hero-pills {
    display: flex;
    gap: 0.6rem;
    flex-wrap: wrap;
}

.hero-pill {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 100px;
    padding: 0.4rem 1rem;
    font-size: 0.78rem;
    color: var(--text-2);
    letter-spacing: 0.02em;
}

.hero-pill-accent {
    border-color: rgba(184,255,87,0.2);
    color: var(--accent);
    background: rgba(184,255,87,0.05);
}

/* ─── CONTENT WRAP ──────────────────────────────────── */
.content-wrap {
    padding: 4rem 7rem 5rem 7rem;
    max-width: 1400px;
    margin: 0 auto;
}

/* ─── INPUT SECTION ─────────────────────────────────── */
.input-label {
    font-size: 0.68rem;
    font-weight: 600;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--text-3);
    margin-bottom: 0.9rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

.input-label-accent {
    color: var(--accent);
}

/* File uploader */
[data-testid="stFileUploader"] {
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
}

[data-testid="stFileUploader"] section {
    background: var(--surface) !important;
    border: 1px solid var(--border-hi) !important;
    border-radius: 16px !important;
    padding: 2.5rem 2rem !important;
    text-align: center !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
}

[data-testid="stFileUploader"] section:hover {
    border-color: rgba(184,255,87,0.35) !important;
    box-shadow: 0 0 0 3px rgba(184,255,87,0.05) !important;
}

[data-testid="stFileUploader"] label,
[data-testid="stFileUploader"] p {
    color: var(--text-2) !important;
    font-size: 0.88rem !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 400 !important;
}

[data-testid="stFileUploader"] small {
    color: var(--text-3) !important;
    font-size: 0.75rem !important;
}

[data-testid="stFileUploader"] button {
    background: rgba(184,255,87,0.1) !important;
    color: var(--accent) !important;
    border: 1px solid rgba(184,255,87,0.25) !important;
    border-radius: 8px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    padding: 0.45rem 1.2rem !important;
}

[data-testid="stFileUploader"] button span {
    color: var(--accent) !important;
}

/* Textarea */
textarea {
    background: var(--surface) !important;
    border: 1px solid var(--border-hi) !important;
    border-radius: 16px !important;
    color: var(--text-1) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.92rem !important;
    line-height: 1.75 !important;
    padding: 1.2rem 1.4rem !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
    resize: vertical !important;
}

textarea:focus {
    border-color: rgba(184,255,87,0.4) !important;
    box-shadow: 0 0 0 3px rgba(184,255,87,0.06) !important;
    outline: none !important;
}

textarea::placeholder { color: var(--text-3) !important; }

/* ─── ANALYZE BUTTON ─────────────────────────────────── */
.stButton > button {
    width: 100% !important;
    background: var(--accent) !important;
    color: #0a0a0a !important;
    border: none !important;
    padding: 1.05rem 2rem !important;
    border-radius: 14px !important;
    font-family: 'Syne', sans-serif !important;
    font-size: 0.95rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.04em !important;
    text-transform: uppercase !important;
    cursor: pointer !important;
    transition: all 0.2s ease !important;
    margin-top: 1.2rem !important;
}

.stButton > button:hover {
    background: #d4ff7a !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 12px 40px rgba(184,255,87,0.2) !important;
}

.stButton > button:active {
    transform: translateY(0px) !important;
}

/* ─── DIVIDER ─────────────────────────────────────────── */
.thin-line {
    height: 1px;
    background: var(--border);
    margin: 1.5rem 0;
}

/* ─── SCORE BLOCK ─────────────────────────────────────── */
.score-wrap {
    background: var(--surface);
    border: 1px solid var(--border-hi);
    border-radius: 24px;
    padding: 3.5rem 3.5rem;
    margin: 2.5rem 0;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 2rem;
    align-items: center;
    position: relative;
    overflow: hidden;
}

.score-wrap::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 300px; height: 300px;
    background: radial-gradient(circle, rgba(184,255,87,0.06) 0%, transparent 65%);
    pointer-events: none;
}

.score-eyebrow {
    font-size: 0.68rem;
    font-weight: 600;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--text-3);
    margin-bottom: 0.6rem;
}

.score-big {
    font-family: 'Syne', sans-serif;
    font-size: 8rem;
    font-weight: 800;
    line-height: 1;
    background: linear-gradient(135deg, var(--accent) 0%, #e0ff9a 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: -0.04em;
}

.score-denom {
    font-family: 'Syne', sans-serif;
    font-size: 3.5rem;
    font-weight: 800;
    color: var(--text-3);
    letter-spacing: -0.03em;
}

.score-right { }

.score-verdict {
    font-family: 'Syne', sans-serif;
    font-size: 1.5rem;
    font-weight: 700;
    color: var(--text-1);
    line-height: 1.3;
    margin-bottom: 1.5rem;
    letter-spacing: -0.01em;
}

.score-bar-wrap {
    background: var(--surface2);
    border-radius: 100px;
    height: 5px;
    overflow: hidden;
    margin-bottom: 1rem;
}

.score-bar-fill {
    height: 100%;
    background: linear-gradient(90deg, var(--accent), #e0ff9a);
    border-radius: 100px;
    box-shadow: 0 0 12px rgba(184,255,87,0.4);
}

.score-tag {
    display: inline-block;
    background: rgba(184,255,87,0.1);
    border: 1px solid rgba(184,255,87,0.2);
    color: var(--accent);
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    padding: 0.35rem 0.8rem;
    border-radius: 100px;
}

/* ─── SUMMARY ─────────────────────────────────────────── */
.summary-wrap {
    background: var(--surface);
    border: 1px solid var(--border);
    border-left: 2px solid var(--accent);
    border-radius: 16px;
    padding: 1.8rem 2rem;
    margin: 1.5rem 0;
}

.summary-text {
    font-size: 0.97rem;
    line-height: 1.85;
    color: var(--text-2);
    font-weight: 300;
}

/* ─── SECTION HEADER ─────────────────────────────────── */
.sec-header {
    display: flex;
    align-items: baseline;
    gap: 0.8rem;
    margin: 3rem 0 1.2rem 0;
}

.sec-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.3rem;
    font-weight: 700;
    color: var(--text-1);
    letter-spacing: -0.01em;
}

.sec-count {
    font-size: 0.72rem;
    font-weight: 500;
    color: var(--text-3);
    letter-spacing: 0.06em;
    text-transform: uppercase;
    background: var(--surface);
    border: 1px solid var(--border);
    padding: 0.2rem 0.65rem;
    border-radius: 100px;
}

/* ─── CARDS ──────────────────────────────────────────── */
.card-item {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.1rem 1.4rem;
    margin-bottom: 0.6rem;
    font-size: 0.9rem;
    line-height: 1.7;
    color: var(--text-2);
    font-weight: 400;
    display: flex;
    align-items: flex-start;
    gap: 0.9rem;
    transition: border-color 0.15s, background 0.15s, transform 0.15s;
}

.card-item:hover {
    transform: translateX(5px);
    background: var(--surface2);
}

.card-pro   { border-left: 2px solid var(--green); }
.card-con   { border-left: 2px solid var(--red); }
.card-rel   { border-left: 2px solid var(--blue); }
.card-focus { border-left: 2px solid var(--amber); }

.card-item:hover.card-pro   { border-color: var(--green); border-left-color: var(--green); }
.card-item:hover.card-con   { border-color: var(--red);  border-left-color: var(--red); }
.card-item:hover.card-rel   { border-color: var(--blue); border-left-color: var(--blue); }
.card-item:hover.card-focus { border-color: var(--amber); border-left-color: var(--amber); }

.card-dot {
    width: 7px; height: 7px;
    border-radius: 50%;
    flex-shrink: 0;
    margin-top: 0.52rem;
}

.dot-pro   { background: var(--green); box-shadow: 0 0 6px var(--green); }
.dot-con   { background: var(--red);   box-shadow: 0 0 6px var(--red); }
.dot-rel   { background: var(--blue);  box-shadow: 0 0 6px var(--blue); }
.dot-focus { background: var(--amber); box-shadow: 0 0 6px var(--amber); }

/* ─── KEYWORDS ───────────────────────────────────────── */
.kw-wrap {
    background: var(--surface);
    border: 1px solid var(--border-hi);
    border-radius: 20px;
    padding: 2.2rem 2.4rem;
    margin-top: 2.5rem;
}

.kw-header {
    display: flex;
    align-items: center;
    gap: 0.8rem;
    margin-bottom: 1.4rem;
}

.kw-title {
    font-family: 'Syne', sans-serif;
    font-size: 1rem;
    font-weight: 700;
    color: var(--text-1);
    letter-spacing: -0.01em;
}

.kw-sub {
    font-size: 0.78rem;
    color: var(--text-3);
    margin-left: auto;
    letter-spacing: 0.04em;
}

.kw-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
}

.kw-pill {
    background: rgba(184,255,87,0.07);
    border: 1px solid rgba(184,255,87,0.18);
    color: var(--accent);
    padding: 0.38rem 0.95rem;
    border-radius: 100px;
    font-size: 0.8rem;
    font-weight: 500;
    letter-spacing: 0.02em;
    transition: background 0.15s, border-color 0.15s;
    cursor: default;
}

.kw-pill:hover {
    background: rgba(184,255,87,0.14);
    border-color: rgba(184,255,87,0.35);
}

/* ─── FOOTER ─────────────────────────────────────────── */
.footer-wrap {
    background: var(--surface);
    border-top: 1px solid var(--border);
    padding: 2rem 7rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-top: 4rem;
}

.footer-left {
    font-family: 'Syne', sans-serif;
    font-size: 0.95rem;
    font-weight: 700;
    color: var(--text-3);
    letter-spacing: -0.01em;
}

.footer-left span { color: var(--accent); }

.footer-right {
    font-size: 0.72rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--text-3);
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

.footer-dot {
    width: 3px; height: 3px;
    border-radius: 50%;
    background: var(--text-3);
    display: inline-block;
}

/* ─── SUCCESS / ERROR ───────────────────────────────── */
[data-testid="stAlert"] {
    border-radius: 12px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.88rem !important;
    background: var(--surface) !important;
    border: 1px solid var(--border-hi) !important;
    color: var(--text-1) !important;
}

/* Spinner */
[data-testid="stSpinner"] > div {
    border-top-color: var(--accent) !important;
}

/* Column gap */
[data-testid="column"] { padding: 0 0.6rem !important; }
[data-testid="column"]:first-child { padding-left: 0 !important; }
[data-testid="column"]:last-child  { padding-right: 0 !important; }

/* Hide Streamlit chrome */
#MainMenu { visibility: hidden; }
footer { visibility: hidden; }
header { visibility: hidden; }

::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--surface2); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: var(--border-hi); }
</style>
""", unsafe_allow_html=True)


def render_bold(text):
    return re.sub(r'\*\*(.+?)\*\*', r'<strong style="color:var(--text-1);font-weight:600;">\1</strong>', text)


# ── HERO ─────────────────────────────────────────────────────
st.markdown("""
<div class="hero-wrap">
    <div class="hero-tag">
        <span class="hero-tag-dot"></span>
        <span class="hero-tag-text">AI-Powered · Mistral · Free</span>
    </div>
    <div class="hero-title">
        Know your resume's<br><span>true worth.</span>
    </div>
    <div class="hero-sub">
        Drop your resume, paste the JD — get a brutally honest breakdown of where you actually stand.
    </div>
    <div class="hero-pills">
        <span class="hero-pill hero-pill-accent">✦ ATS Score</span>
        <span class="hero-pill">Keyword gaps</span>
        <span class="hero-pill">Strengths & weaknesses</span>
        <span class="hero-pill">What to fix</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ── INPUTS ───────────────────────────────────────────────────
st.markdown('<div class="content-wrap">', unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="medium")

with col1:
    st.markdown('<div class="input-label"><span class="input-label-accent">01</span> &nbsp;Your Resume</div>', unsafe_allow_html=True)
    resume_file = st.file_uploader(
        "Upload PDF or TXT",
        type=["pdf", "txt"],
    )
    if resume_file:
        st.markdown(f'<div style="font-size:0.82rem;color:var(--green);margin-top:0.6rem;font-weight:600;letter-spacing:0.03em;display:flex;align-items:center;gap:0.4rem;"><span style="width:6px;height:6px;border-radius:50%;background:var(--green);display:inline-block;box-shadow:0 0 8px var(--green);"></span> {resume_file.name}</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="input-label"><span class="input-label-accent">02</span> &nbsp;Job Description</div>', unsafe_allow_html=True)
    jd_text = st.text_area(
        "Job Description",
        height=224,
        placeholder="Paste the full job description here — role, responsibilities, requirements...",
        label_visibility="collapsed"
    )

analyze_btn = st.button("✦  Analyze My Resume", use_container_width=True)

# ── RESULTS ──────────────────────────────────────────────────
if analyze_btn:
    if not resume_file:
        st.error("Please upload your resume first.")
    elif not jd_text.strip():
        st.error("Please paste a job description.")
    else:
        with st.spinner("Analyzing with Mistral AI..."):
            if resume_file.type == "application/pdf":
                try:
                    import pdfplumber
                    with pdfplumber.open(resume_file) as pdf:
                        resume_text = "\n".join(p.extract_text() or "" for p in pdf.pages)
                except Exception as e:
                    st.error(f"Couldn't read PDF: {e}")
                    st.stop()
            else:
                resume_text = resume_file.read().decode("utf-8", errors="ignore")

            if not resume_text.strip():
                st.error("Couldn't extract text. Try a text-based PDF.")
                st.stop()

            result = analyze_resume(resume_text, jd_text)

        if result.get("error"):
            st.error(f"Analysis failed: {result['error']}")
        else:
            st.success("Analysis complete — here's your breakdown.")

            # Score
            score = result.get("ats_score", 0)
            if score >= 75:
                verdict = "Strong match.<br>Go send that application."
                score_tag = "Ready to Apply"
            elif score >= 50:
                verdict = "Decent fit.<br>A few gaps to close."
                score_tag = "Almost There"
            else:
                verdict = "Not quite there yet.<br>Here's what to fix."
                score_tag = "Needs Work"

            st.markdown(f"""
            <div class="score-wrap">
                <div class="score-left">
                    <div class="score-eyebrow">ATS Compatibility Score</div>
                    <div>
                        <span class="score-big">{score}</span>
                        <span class="score-denom">/100</span>
                    </div>
                    <div class="score-tag" style="margin-top:1.2rem;">{score_tag}</div>
                </div>
                <div class="score-right">
                    <div class="score-verdict">{verdict}</div>
                    <div class="score-bar-wrap">
                        <div class="score-bar-fill" style="width:{score}%"></div>
                    </div>
                    <div style="font-size:0.72rem;color:var(--text-3);margin-top:0.5rem;letter-spacing:0.06em;">{score} out of 100 points</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            # Summary
            st.markdown(f"""
            <div class="summary-wrap">
                <div class="summary-text">{result.get("summary", "N/A")}</div>
            </div>
            """, unsafe_allow_html=True)

            # Pros
            pros = result.get("pros", [])
            st.markdown(f'<div class="sec-header"><span class="sec-title">What\'s Working</span><span class="sec-count">{len(pros)} strengths</span></div>', unsafe_allow_html=True)
            for p in pros:
                st.markdown(f'<div class="card-item card-pro"><span class="card-dot dot-pro"></span><span>{render_bold(p)}</span></div>', unsafe_allow_html=True)

            st.markdown('<div class="thin-line"></div>', unsafe_allow_html=True)

            # Cons
            cons = result.get("cons", [])
            st.markdown(f'<div class="sec-header"><span class="sec-title">What\'s Missing</span><span class="sec-count">{len(cons)} gaps</span></div>', unsafe_allow_html=True)
            for c in cons:
                st.markdown(f'<div class="card-item card-con"><span class="card-dot dot-con"></span><span>{render_bold(c)}</span></div>', unsafe_allow_html=True)

            st.markdown('<div class="thin-line"></div>', unsafe_allow_html=True)

            # Relevant
            relevant = result.get("relevant", [])
            st.markdown(f'<div class="sec-header"><span class="sec-title">What Aligns</span><span class="sec-count">{len(relevant)} matches</span></div>', unsafe_allow_html=True)
            for r in relevant:
                st.markdown(f'<div class="card-item card-rel"><span class="card-dot dot-rel"></span><span>{render_bold(r)}</span></div>', unsafe_allow_html=True)

            st.markdown('<div class="thin-line"></div>', unsafe_allow_html=True)

            # Focus
            focus = result.get("focus_areas", [])
            st.markdown(f'<div class="sec-header"><span class="sec-title">What to Work On</span><span class="sec-count">{len(focus)} areas</span></div>', unsafe_allow_html=True)
            for f in focus:
                st.markdown(f'<div class="card-item card-focus"><span class="card-dot dot-focus"></span><span>{render_bold(f)}</span></div>', unsafe_allow_html=True)

            # Keywords
            keywords = result.get("missing_keywords", [])
            if keywords:
                pills_html = "".join(f'<span class="kw-pill">{kw}</span>' for kw in keywords)
                st.markdown(f"""
                <div class="kw-wrap">
                    <div class="kw-header">
                        <div class="kw-title">Keywords to add</div>
                        <div class="kw-sub">{len(keywords)} missing terms</div>
                    </div>
                    <div class="kw-pills">{pills_html}</div>
                </div>
                """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# ── FOOTER ───────────────────────────────────────────────────
st.markdown("""
<div class="footer-wrap">
    <div class="footer-left">Resume<span>AI</span></div>
    <div class="footer-right">
        LangChain <span class="footer-dot"></span>
        Mistral AI <span class="footer-dot"></span>
        Streamlit
    </div>
</div>
""", unsafe_allow_html=True)