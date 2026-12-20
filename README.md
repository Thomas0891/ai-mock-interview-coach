<div align="center">

# 🎯 AI Mock Interview Coach

### Role-based interview practice with transparent scoring, feedback and follow-ups

![Python 3](https://img.shields.io/badge/Python%203-informational?style=flat-square)
![NLP](https://img.shields.io/badge/NLP-informational?style=flat-square)
![LLMs-ready](https://img.shields.io/badge/LLMs-ready-informational?style=flat-square)
![Streamlit-ready](https://img.shields.io/badge/Streamlit-ready-informational?style=flat-square)
![No Dependencies](https://img.shields.io/badge/No%20Dependencies-informational?style=flat-square)

**Built by S Thomas · Final-year B.Tech CSE '27 · AI/ML Engineer**

</div>

---

## 📖 Overview

Interview practice usually gives questions but no feedback. This coach asks **role-specific questions** for AI/ML Engineer, Data Scientist and Data Analyst, scores every answer transparently on **relevance, structure, depth and specificity**, explains exactly what was missing, asks probing follow-ups, and ends with a verdict summary — so you know what to improve before the real interview.

## ✨ Features

- **3 roles, 18 questions** — AI/ML Engineer, Data Scientist, Data Analyst
- **Transparent scoring** — relevance + structure + depth + specificity, fully explainable
- **Actionable feedback** — missing keywords and structure tips for every answer
- **Probing follow-ups** — deeper questions when answers are shallow
- **Verdict summary** — overall readiness at the end of the session
- **Animated dashboard** — chat-style interview UI
- **Zero dependencies** — pure Python standard library, no API key needed

## 🏗️ Architecture

```text
Role selection ──► Question bank ──► Candidate answer
                                          │
                        Scoring engine (relevance · structure · depth · specificity)
                                          │
                        Feedback + missing points + follow-up question
                                          │
                        Session verdict & improvement plan
```

## 🖼️ Dashboard / Screenshots

Run the project locally (steps below) and open the animated dark-glass dashboard at
**http://localhost:8000** — or simply open `dashboard.html` directly in your browser
for demo mode. To add screenshots to this README on GitHub, save images under
`docs/` and reference them like `![Dashboard](docs/dashboard.png)`.

## 🚀 Installation

> **Good news:** no external dependencies. Python 3.10+ standard library only.

```bash
# 1. Clone the repository
git clone https://github.com/Thomas0891/ai-mock-interview-coach.git

# 2. Enter the project folder
cd ai-mock-interview-coach

# 3. (Optional) verify Python
python3 --version
```

## ▶️ Run

```bash
# Start the dashboard + API server
python3 server.py
```

Then open **http://localhost:8000** in your browser.

```bash
# Or run the core engine demo in the terminal
python3 core.py
```

## 🧭 Usage — Step by Step

1. Start the server: `python3 server.py` and open http://localhost:8000
2. Choose your target role: AI/ML Engineer, Data Scientist or Data Analyst
3. Answer each question in 60–120 words — use structure: situation → action → result
4. Read the score breakdown and feedback after every answer
5. Answer the follow-up question to practise thinking on your feet
6. Finish the session and review your verdict + improvement areas
7. Run `python3 core.py` for a terminal scoring demo

## 🧪 Testing

```bash
python3 -m unittest discover -s tests -v
```

All unit tests should pass before you change any code — run them again after edits.

## 📁 Project Structure

```text
ai-mock-interview-coach/
├── core.py          # Tested core engine (pure Python)
├── server.py        # Local API + dashboard server (stdlib only)
├── dashboard.html   # Animated dashboard UI
├── static/          # Dashboard assets served by server.py
├── tests/           # Unit tests (unittest)
├── requirements.txt # No external dependencies
└── README.md        # You are here
```

## 🛠️ Tech Stack

`Python` · `NLP` · `LLMs-ready design` · `Streamlit-ready` · `Rule-based Scoring`

## 🔮 Future Improvements

- LLM-powered question generation from a candidate's resume
- Voice answers with speech-to-text and speaking feedback
- Company-specific question sets (product vs service companies)
- Progress tracking across sessions with score history charts
- Hindi / regional-language interview practice

## ⚠️ Honest Limitations

Scoring is transparent and rule-based — explainable, but not a human interviewer. Use it to structure answers, and also practise speaking aloud with a friend or mentor.

---

## 👨‍💻 Author

**S Thomas** — Final-year B.Tech CSE '27 · AI/ML Engineer  
Machine Learning · Computer Vision · Generative AI

[![Portfolio](https://img.shields.io/badge/Portfolio-Visit-0ea5e9?style=for-the-badge)](https://portfolio-gamma-sable-67.vercel.app)
[![GitHub](https://img.shields.io/badge/GitHub-Thomas0891-181717?style=for-the-badge&logo=github)](https://github.com/Thomas0891)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0a66c2?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/thomas-joseph28)

> Open to full-time AI/ML Engineer, Data Scientist and Data Analyst roles across India and remote from **Q2 2027**.

