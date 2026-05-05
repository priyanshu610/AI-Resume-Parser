import os
import json
import sys
from parser import analyze_resume
from dotenv import load_dotenv

load_dotenv()

def read_resume(path: str) -> str:
    if path.endswith(".pdf"):
        try:
            import pdfplumber
            with pdfplumber.open(path) as pdf:
                return "\n".join(page.extract_text() or "" for page in pdf.pages)
        except Exception as e:
            print(f"Error reading PDF: {e}")
            sys.exit(1)
    else:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()

def print_section(title: str, items: list, emoji: str):
    print(f"\n{emoji}  {title}")
    print("-" * 50)
    for item in items:
        print(f"  • {item}")

def main():
    print("\n" + "=" * 60)
    print("         📄 ResumeAI Analyzer — Terminal Mode")
    print("=" * 60)

    # Get resume path
    if len(sys.argv) >= 2:
        resume_path = sys.argv[1]
    else:
        resume_path = input("\nEnter path to your resume (PDF or TXT): ").strip()

    if not os.path.exists(resume_path):
        print(f"❌ File not found: {resume_path}")
        sys.exit(1)

    # Get JD
    if len(sys.argv) >= 3:
        jd_path = sys.argv[2]
        if os.path.exists(jd_path):
            with open(jd_path, "r") as f:
                jd_text = f.read()
        else:
            jd_text = sys.argv[2]  # treat as raw text if not a file
    else:
        print("\nPaste the Job Description below.")
        print("When done, press Enter twice + type END and press Enter:")
        lines = []
        while True:
            line = input()
            if line.strip() == "END":
                break
            lines.append(line)
        jd_text = "\n".join(lines)

    if not jd_text.strip():
        print("❌ Job description cannot be empty.")
        sys.exit(1)

    # Read resume
    print("\n⏳ Reading resume...")
    resume_text = read_resume(resume_path)
    if not resume_text.strip():
        print("❌ Could not extract text from resume.")
        sys.exit(1)

    # Analyze
    print("🤖 Analyzing with Mistral AI... Please wait\n")
    result = analyze_resume(resume_text, jd_text)

    if result.get("error"):
        print(f"❌ Error: {result['error']}")
        sys.exit(1)

    # Print Results
    print("\n" + "=" * 60)
    print("                    📊 RESULTS")
    print("=" * 60)

    # ATS Score
    score = result.get("ats_score", 0)
    if score >= 75:
        label = "Excellent Match 🎉"
    elif score >= 50:
        label = "Good Match 👍"
    else:
        label = "Needs Improvement ⚠️"

    print(f"\n🎯 ATS Score: {score}/100 — {label}")

    # Summary
    print(f"\n📝 Summary")
    print("-" * 50)
    print(f"  {result.get('summary', 'N/A')}")

    # Sections
    print_section("Strengths (Pros)", result.get("pros", []), "✅")
    print_section("Weaknesses (Cons)", result.get("cons", []), "❌")
    print_section("What's Relevant", result.get("relevant", []), "🎯")
    print_section("What to Focus On", result.get("focus_areas", []), "🔧")
    print_section("Missing Keywords", result.get("missing_keywords", []), "🔑")

    print("\n" + "=" * 60)
    print("✅ Analysis complete!")
    print("=" * 60 + "\n")

if __name__ == "__main__":
    main()
