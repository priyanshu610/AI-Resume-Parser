# 📄 ResumeAI Analyzer

An AI-powered resume analyzer built with **LangChain + Mistral AI + Streamlit**.

Upload your resume and paste a job description — get instant ATS score, pros/cons, relevant skills, focus areas, and missing keywords.

## 🚀 Features

- ✅ ATS Compatibility Score (0–100)
- ✅ Pros & Cons of your resume vs the JD
- ✅ What's relevant between your resume and the role
- ✅ What you need to focus on / improve
- ✅ Missing keywords to add to your resume
- ✅ Overall AI summary
- ✅ Supports PDF and TXT resumes

## 🛠️ Tech Stack

- **Mistral AI** — LLM for analysis
- **LangChain** — Prompt chaining
- **pdfplumber** — PDF text extraction
- **Streamlit** — Web UI

## ⚙️ Setup (Local)

```bash
git clone https://github.com/yourusername/resume-ai-analyzer
cd resume-ai-analyzer
python -m venv venv
source venv/bin/activate  # Mac/Linux
pip install -r requirements.txt
cp .env.example .env  # Add your MISTRAL_API_KEY
streamlit run app.py
```

## ☁️ Deploy on Streamlit Cloud

1. Push to GitHub
2. Go to [streamlit.io/cloud](https://streamlit.io/cloud) → New App
3. Add `MISTRAL_API_KEY` in **Settings → Secrets**
4. Deploy!

## 🔑 Environment Variables

| Variable | Description |
|----------|-------------|
| `MISTRAL_API_KEY` | Your Mistral AI API key |
