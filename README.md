# 🥗 Diet Agent (Gemini + LangChain + LangGraph + Google Sheets)

This is a diet and nutrition chatbot built using:

- Google Gemini 2.5 Flash
- LangChain
- LangGraph
- Streamlit
- Google Sheets API

The agent only answers diet/nutrition-related questions and logs all conversations into Google Sheets.

---

## 🚀 Features

- Diet-only intelligent assistant
- Rejects non-diet questions
- Asks for missing details automatically
- Logs user input + AI response to Google Sheets
- Works in:
  - Terminal mode
  - Streamlit Web UI

---

## 📦 Installation Guide

### 1️⃣ Clone the repository


git clone <your-repo-link>
cd <repo-folder>


---

### 2️⃣ Create Virtual Environment

Windows:


python -m venv venv
venv\Scripts\activate


Mac/Linux:


python3 -m venv venv
source venv/bin/activate


---

### 3️⃣ Install Dependencies


pip install -r requirements.txt


If requirements.txt is missing, install manually:


pip install langchain langgraph langchain-google-genai gspread google-auth python-dotenv streamlit


---

## 🔑 Setup Required

### 1️⃣ Create .env file

Create a file named `.env` in the project root:


GOOGLE_API_KEY=YOUR_GEMINI_API_KEY


---

### 2️⃣ Setup Google Sheets API

- Go to Google Cloud Console
- Enable:
  - Google Sheets API
  - Google Drive API
- Create Service Account
- Generate JSON Key
- Download it
- Rename it to:


credentials.json


- Place it in project root

---

### 3️⃣ Create Google Sheet

Create a sheet named:


EliteAgentLogs


Add header row:


UserInput | Output | Timestamp


Share the sheet with the Service Account email (Editor access).

---

## 🖥️ Run the Application

### Terminal Chat Mode


python main.py


Type `exit` to quit.

---

### Streamlit Web UI


streamlit run app.py


Open the browser link shown in terminal.

---

## 🧠 Example Usage


21 male 170cm 70kg goal weight loss veg
Make 7-day Indian diet plan
