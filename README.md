# AI Interview Simulator

A small FastAPI + vanilla JS app that:
1) Uploads a resume (PDF)
2) Generates interview questions by selected role
3) Lets you submit answers and gets an LLM-based rubric score

---

## Project structure
- `Backend/main.py` — FastAPI server + REST endpoints + serves static UI
- `Backend/static/` — frontend (`index.html`, `script.js`, `style.css`)
- `Backend/question_generator.py` — role-based question templates
- `Backend/answer_evaluator.py` — rubric prompt + normalization
- `Backend/llm_client.py` — OpenAI-compatible JSON output helper

---

## Setup
### 1) Install dependencies
```bash
pip install -r requirements.txt
```

### 2) Configure environment variables (for scoring)
At minimum for real LLM grading:
- `OPENAI_API_KEY`

Optional:
- `OPENAI_BASE_URL` (for OpenAI-compatible gateways; otherwise omit)
- `OPENAI_MODEL` (default: `gpt-4o-mini`)

Example (Windows CMD):
```bat
set OPENAI_API_KEY=your_key_here
set OPENAI_MODEL=gpt-4o-mini
```

If `OPENAI_API_KEY` is missing, the app will still work, but scoring returns deterministic fallback rubric data.

---

## Run
From repo root (`AI Interview Simulator`):
```bash
uvicorn Backend.main:app --reload --port 8000
```

Open:
- http://127.0.0.1:8000/

---

## How to use
1. Upload a PDF resume
2. Choose a role (dropdown)
3. Click **Start Interview**
4. Type an answer and click **Submit & Score**

---

## Internal Server Error troubleshooting (500)
The backend endpoints involved are:
- `GET /start-interview/{session_id}/{role}`
- `POST /submit-answer/{session_id}`

If you see 500:
- Check browser Network tab for the failing request and response body.
- Server logs (terminal running uvicorn) will include messages like:
  - `[start-interview] Unexpected error: ...`
  - `[submit-answer] LLM grading error: ...`

Common causes fixed in this update:
- Submitting an answer before starting the interview (missing `questions`)
- Missing role for the session
- LLM JSON/grading failures (now returns a safe fallback instead of crashing)

---

## Notes
- Sessions are stored in-memory (`app.state.sessions`). Restarting the server clears sessions.
- For production use, move sessions to a persistent store.

