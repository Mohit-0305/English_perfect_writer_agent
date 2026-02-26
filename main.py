from datetime import datetime
from dotenv import load_dotenv
from typing_extensions import TypedDict

import gspread
from google.oauth2.service_account import Credentials

from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, START, END

# Load .env
load_dotenv()

# Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.5
)

# Google Sheets
SCOPE = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]
creds = Credentials.from_service_account_file("credentials.json", scopes=SCOPE)
client = gspread.authorize(creds)

sheet = client.open("EliteAgentLogs").sheet1  # must match exactly

# LangGraph state
class AgentState(TypedDict):
    input: str
    output: str

def agent_node(state: AgentState) -> AgentState:
    user_input = (state.get("input") or "").strip()

    if not user_input:
        return {"input": "", "output": "Please paste your text or tell me what you want to write 🙂"}

    # -------- ENGLISH ONLY GATE --------
    classify_prompt = f"""
Return ONLY one word: ENGLISH or NOT_ENGLISH.

ENGLISH means:
- grammar correction, spelling, punctuation
- rewriting/paraphrasing
- email/message writing
- resume/cover letter text editing
- tone improvement (formal, casual, polite)
- clarity/fluency improvement

NOT_ENGLISH means:
- coding/debugging, math solutions, diet, medical, legal, politics, etc.

User query/text:
{user_input}
"""
    try:
        label = llm.invoke(classify_prompt).content.strip().upper()
    except Exception as e:
        return {"input": user_input, "output": f"GEMINI_ERROR: {type(e).__name__}: {e}"}

    if "ENGLISH" not in label or "NOT_ENGLISH" in label:
        output = (
            "I only help with **English writing & grammar** ✍️\n\n"
            "Examples:\n"
            "- 'Correct this paragraph and make it formal'\n"
            "- 'Write a professional email asking for internship'\n"
            "- 'Rewrite this to sound confident'\n"
        )
        try:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            sheet.append_row([user_input, output, timestamp])
        except:
            pass
        return {"input": user_input, "output": output}

    # -------- ENGLISH RESPONSE --------
    english_prompt = f"""
You are an English Writing + Grammar assistant.

Rules:
- Only English writing help.
- If user provides text: return:
  1) Corrected version
  2) Improved version (more natural)
  3) Short notes (max 5 bullets) on key fixes
- If user asks to write something new: ask for missing details like:
  purpose, audience, tone (formal/casual), length, key points.
- Keep meaning same unless user asks to change meaning.
- Do not add fake facts.

User:
{user_input}
"""
    try:
        result = llm.invoke(english_prompt).content
    except Exception as e:
        result = f"GEMINI_ERROR: {type(e).__name__}: {e}"

    # Log to sheet (ONLY 3 columns)
    try:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        sheet.append_row([user_input, result, timestamp])
    except Exception as e:
        result += f"\n\n[SHEETS_LOG_FAILED: {type(e).__name__}: {e}]"

    return {"input": user_input, "output": result}

# Build graph
graph = StateGraph(AgentState)
graph.add_node("agent", agent_node)
graph.add_edge(START, "agent")
graph.add_edge("agent", END)
app = graph.compile()

# Terminal Chat Mode
if __name__ == "__main__":
    print("\n✍️ English Writer + Grammar Corrector (type 'exit' to quit)\n")

    while True:
        user_text = input("You: ").strip()
        if user_text.lower() in ["exit", "quit"]:
            print("Bye 👋")
            break

        out = app.invoke({"input": user_text, "output": ""})
        print("\nAgent:\n" + out["output"] + "\n")