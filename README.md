# P02 - Megthiran AI Support Agent

## Purpose
A small internship-support web assistant that answers common program-related questions, explains basic submission guidance, retrieves information from a starter knowledge base, and escalates unresolved queries.

## Features
- Flask-based web interface.
- Starter FAQ knowledge base for internship/project support.
- Keyword-based matching with source labels.
- Clear fallback and escalation instructions for unanswered questions.
- Optional OpenAI-compatible LLM endpoint to phrase answers using approved context.
- JSON support endpoint and health endpoint.

## Setup
1. Install Python 3.10 or later.
2. Open a terminal in this `source` folder.
3. Create a virtual environment: `python -m venv venv`
4. Activate it: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (macOS/Linux).
5. Install dependencies: `pip install -r requirements.txt`
6. Run: `python app.py`
7. Open `http://127.0.0.1:5001`.

## Example questions
- What should a project submission include?
- How often should interns submit progress reports?
- What should I do if my issue is not solved?
- How can I get help with a Python error?

## Optional LLM integration
Set `LLM_API_KEY`, `LLM_API_URL`, and optionally `LLM_MODEL` as environment variables. Use the exact endpoint and payload required by your chosen provider. The application still works with its local FAQ responses if no API is configured.

## API
- `GET /` – web interface
- `POST /support` – JSON: `{"question":"your question"}`
- `GET /health` – status and FAQ count

## Important
This is a starter support assistant. Replace sample FAQ content with approved internship documents and verify policies with the organization. Do not use it to make official academic, HR, or deadline decisions without human confirmation.

## Internship Tasks
- T1_app.py: LLM app with structured prompting (starter)
- T2_rag_assistant.py: RAG assistant (starter)
- T3_extract_summarize.py: PDF text extraction (starter)
- T4_safe_agent.py: Tool-using agent (starter)
- T5_evaluate.py: Response evaluation sheet
- T6_integrated_app.py: UI/API integration (starter)

Final project files: app.py, requirements.txt
