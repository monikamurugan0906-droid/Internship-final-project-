import os
import re
import requests
from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

# Starter knowledge base. Replace or extend with approved internship resources.
FAQS = [
    {
        "topic": "project submission",
        "keywords": ["project", "submission", "submit", "source code", "report"],
        "answer": "A project submission should include the source code and a short project report.",
        "source": "Internship Project Guidelines"
    },
    {
        "topic": "weekly progress",
        "keywords": ["weekly", "progress", "report", "mentor"],
        "answer": "Interns should submit weekly progress reports to their mentor.",
        "source": "Internship Guide"
    },
    {
        "topic": "unresolved issue",
        "keywords": ["issue", "problem", "unresolved", "help", "escalate"],
        "answer": "If an issue remains unresolved, contact the assigned internship coordinator.",
        "source": "Internship Support Policy"
    },
    {
        "topic": "programming support",
        "keywords": ["python", "program", "code", "error", "debug"],
        "answer": "Share the error message, the relevant code section and the steps you tried so the mentor can help troubleshoot it.",
        "source": "Technical Support Guide"
    }
]

PAGE = """
<!doctype html>
<html><head><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Megthiran AI Support Agent</title>
<style>
body{font-family:Arial,sans-serif;background:#f3f6f8;color:#183247;margin:0}
main{max-width:820px;margin:28px auto;background:white;padding:24px;border-radius:14px}
h1{color:#087e8b;margin-bottom:5px}.muted{color:#60717a}
textarea{width:100%;box-sizing:border-box;padding:12px;border:1px solid #c7d1d8;border-radius:8px;margin:10px 0}
button{background:#087e8b;color:white;border:0;border-radius:8px;padding:11px 18px}
.panel{white-space:pre-wrap;background:#f4f8f9;border-radius:10px;padding:15px;margin-top:16px}
small{color:#52636b}
</style></head><body><main>
<h1>Megthiran AI Support Agent</h1>
<p class="muted">Ask internship and programming-support questions. Unresolved issues can be escalated.</p>
<form id="form">
<textarea id="question" rows="4" placeholder="Type your question..." required></textarea>
<button type="submit">Get Support</button>
</form>
<div id="result" class="panel" style="display:none"></div>
<script>
document.getElementById('form').addEventListener('submit', async e=>{
 e.preventDefault();
 const out=document.getElementById('result'); out.style.display='block';
 out.textContent='Finding a helpful answer...';
 const r=await fetch('/support',{method:'POST',
  headers:{'Content-Type':'application/json'},
  body:JSON.stringify({question:document.getElementById('question').value})});
 const d=await r.json();
 out.textContent=(d.answer||d.error)+
  (d.source?'\\nSource: '+d.source:'')+
  (d.escalation?'\\n\\nEscalation: '+d.escalation:'');
});
</script></main></body></html>
"""

def normalize(text):
    return re.findall(r"[a-z0-9]+", text.lower())

def find_faq(question):
    words = set(normalize(question))
    best_item, best_score = None, 0
    for item in FAQS:
        score = len(words.intersection(item["keywords"]))
        if score > best_score:
            best_item, best_score = item, score
    return best_item if best_score > 0 else None

def ask_optional_llm(question, context):
    """Optional OpenAI-compatible endpoint. If not configured, use FAQ evidence."""
    api_key = os.getenv("LLM_API_KEY")
    api_url = os.getenv("LLM_API_URL")
    model = os.getenv("LLM_MODEL", "gpt-4o-mini")
    if not api_key or not api_url:
        return None
    try:
        response = requests.post(
            api_url,
            headers={"Authorization": f"Bearer {api_key}",
                     "Content-Type": "application/json"},
            json={
                "model": model,
                "temperature": 0.2,
                "messages": [
                    {"role": "system", "content":
                     "You are an internship support assistant. Answer only from "
                     "the provided approved context. Do not invent policies, "
                     "deadlines, marks, or approvals. If context is insufficient, "
                     "say so and recommend contacting the coordinator."},
                    {"role": "user", "content":
                     f"Approved context: {context}\nQuestion: {question}"}
                ]
            },
            timeout=35
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"].strip()
    except Exception as exc:
        print("Optional LLM request failed:", exc)
        return None

@app.route("/")
def home():
    return render_template_string(PAGE)

@app.route("/support", methods=["POST"])
def support():
    data = request.get_json(silent=True) or {}
    question = data.get("question", "")
    if not isinstance(question, str) or not question.strip():
        return jsonify(error="Please enter a question."), 400

    item = find_faq(question)
    if item:
        llm_answer = ask_optional_llm(question, item["answer"])
        answer = llm_answer or item["answer"]
        return jsonify(answer=answer, source=item["source"], escalation=None)

    return jsonify(
        answer=("I could not find a reliable answer in the current support "
                "knowledge base. Please share the exact error or refer to your "
                "mentor for guidance."),
        source="No matching approved resource",
        escalation=("Contact your assigned mentor or internship coordinator "
                    "and include your question, relevant code/error message, "
                    "and the steps already tried.")
    )

@app.route("/health")
def health():
    return jsonify(status="ok", knowledge_items=len(FAQS))

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)
