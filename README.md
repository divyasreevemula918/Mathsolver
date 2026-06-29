# 🧮 Math Solver + Search Assistant (Streamlit + Groq + LangChain)

An AI-powered assistant that can solve math problems, answer general knowledge questions, and perform reasoning using Groq LLM + LangChain tools with a Streamlit chat interface.

---

## 🚀 Features

- ⚡ Fast responses using Groq API
- 🧠 AI agent using LangChain (ReAct agent)
- ➗ Math solving using calculator tool
- 📚 Wikipedia search integration
- 💬 Chat-style Streamlit UI
- 🔐 Secure API key input from sidebar

---

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- Groq API
- Wikipedia API Wrapper

---

## 📂 Project Structure

mathsolver/
│── app.py
│── requirements.txt
│── .gitignore
│── README.md
│── venv/

---

## 📦 Installation

### Step 1: Clone repo
git clone https://github.com/your-username/mathsolver.git
cd mathsolver

---

### Step 2: Create virtual environment
python -m venv venv

Activate environment:

Windows:
venv\Scripts\activate

Mac/Linux:
source venv/bin/activate

---

### Step 3: Install dependencies
pip install -r requirements.txt

---

## 🔑 API KEY SETUP

Get your Groq API key from:
https://console.groq.com/

Then paste it inside the Streamlit sidebar when running the app.

---

## ▶️ RUN PROJECT

streamlit run app.py

Then open:
http://localhost:8501

---

## 💡 EXAMPLE QUESTIONS

Math:
15 * 980
sqrt(144)
(50 * 12) / 4

Knowledge:
Who is Albert Einstein?
What is Newton's Second Law?

Reasoning:
A train travels 120 km in 2 hours. What is its speed?
If 3 pens cost $10, what is cost of 12 pens?

---

## ⚠️ COMMON ERRORS FIX

LLMMathChain Error:
ValueError: unknown format from LLM

Fix:
Do NOT use LLMMathChain → replace with Python calculator function.

---

Groq Model Error:
Use only supported models like:
- llama-3.1-8b-instant
- llama-3.3-70b-versatile

---

## 🧹 .gitignore

venv/
__pycache__/
.env
.streamlit/

---

## 👨‍💻 AUTHOR

Divya

Built using Streamlit + LangChain + Groq

---

## 📜 LICENSE

Free to use for learning and personal projects
