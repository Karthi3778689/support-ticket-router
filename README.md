# 🎫 Agentic Support Ticket Router

A multi-agent AI system that automatically classifies customer support
tickets, determines urgency, drafts a response, and logs a routing
record — all coordinated by a central **Orchestrator**.

Built for a mini project on **Agentic AI**, using Flask for the web layer.
**Only dependency: Flask.** No external ML APIs, no API keys, works
100% offline.

---

## 🧠 Why This Is "Agentic AI"

This project demonstrates the **core agentic AI pattern**: multiple
**specialist agents**, each with one responsibility, coordinated by an
**orchestrator** that controls execution order and passes data between
agents — where later agents depend on earlier agents' outputs, not just
the raw input.

| Agent | Role | Depends On |
|---|---|---|
| **Classifier Agent** | Determines ticket category (Billing/Technical/Account/General) | Raw ticket text |
| **Priority Agent** | Determines urgency (Low/Medium/High/Critical) | Raw text + Classifier's category |
| **Response Agent** | Drafts a reply template | Classifier's category + Priority Agent's urgency |
| **Logger Agent** | Compiles final routing record (team, SLA, timestamp) | Outputs of all three previous agents |
| **Orchestrator** | Coordinates the full pipeline | — |

This dependency chain (each agent building on the last) is what makes
this **agentic** rather than a single function with if/else logic
scattered inline — each concern is isolated into its own agent module,
exactly like how a real multi-agent LLM system would be structured
(just using deterministic rules instead of LLM calls for the "reasoning").

---

## 📁 Project Structure

```
support-ticket-router/
├── backend/
│   ├── app.py                  # Flask entry point & routes
│   ├── orchestrator.py         # Coordinates all agents
│   ├── requirements.txt
│   └── agents/
│       ├── classifier_agent.py
│       ├── priority_agent.py
│       ├── response_agent.py
│       └── logger_agent.py
├── frontend/
│   ├── templates/index.html
│   └── static/
│       ├── style.css
│       └── script.js
├── sample_data/
│   └── sample_tickets.json     # Demo tickets for the dropdown
├── .gitignore
└── README.md
```

---

## 🛠️ Setup Instructions (VS Code)

### 1. Open the project
Unzip, then in VS Code: `File → Open Folder` → select the `support-ticket-router` folder itself.

### 2. Open a terminal and create a virtual environment
```powershell
python -m venv venv
```

Activate it:
```powershell
& ".\venv\Scripts\Activate.ps1"
```
(If you get a "scripts disabled" error, run this once, then retry:
`Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`)

You should see `(venv)` appear at the start of your prompt.

### 3. Install dependencies
```powershell
cd backend
pip install -r requirements.txt
```
This is fast — Flask is the only package.

### 4. Run the app
```powershell
python app.py
```

Open the printed URL (usually `http://127.0.0.1:5000`) in your browser.

### 5. Try it out
- Pick a sample ticket from the dropdown, or paste your own
- Click **"Route Ticket"**
- Watch each agent's output appear, plus the final routing record

**Every time you open a new terminal**, redo steps 2 (activate) and
navigate back into `backend` before running `python app.py` again.

---

## 🚀 Push to GitHub

From the `support-ticket-router` root folder:

```bash
git init
git add .
git commit -m "Initial commit: Agentic Support Ticket Router"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo-name>.git
git push -u origin main
```

---

## 🎤 Viva / Demo Q&A Prep

**Q: What makes this "agentic AI"?**
A: Four independent agents each handle one responsibility, and the
Orchestrator manages their execution order and data hand-off. The
Priority Agent's decision depends on the Classifier's output, and the
Logger Agent depends on all three previous agents' outputs — that
dependency chain is the multi-agent coordination pattern.

**Q: Why no LLM/GPT API?**
A: To keep the system free, instant, and 100% reliable for demo
purposes — no API keys, no internet dependency, no rate limits. The
architecture (specialist agents + orchestration) is identical to what
you'd use with an LLM-based agent system; here the "reasoning" inside
each agent is rule-based instead of LLM-based.

**Q: How does the Classifier Agent work?**
A: It scores the ticket text against keyword sets for each category
(Billing, Technical, Account, General) and picks the category with the
highest keyword match count.

**Q: How does the Priority Agent decide urgency?**
A: It checks for urgency-signaling phrases (like "urgent", "asap",
"down") first; if none are found, it falls back to a baseline urgency
level tied to the ticket's category.

**Q: How would you extend this with a real LLM?**
A: Replace the Classifier and Response agents' rule-based logic with
calls to an LLM API for more nuanced category detection and
more natural response drafting — the Orchestrator's structure wouldn't
need to change at all, since it just coordinates whichever agents are
plugged in.

**Q: What's the tech stack?**
A: Flask backend (Python), vanilla HTML/CSS/JS frontend, multi-agent
orchestration pattern using pure Python rule-based logic for each agent.

---

## ⚠️ Troubleshooting

- **"flask is not installed" / ModuleNotFoundError** → make sure
  `(venv)` shows in your terminal prompt, then re-run
  `pip install -r requirements.txt` from inside `backend/`.
- **Port 5000 already in use** → change the port in the last line of
  `app.py`, e.g. `app.run(debug=True, port=5001)`.
- **Blank page / CSS not loading** → make sure you're running
  `python app.py` from inside the `backend/` folder.
