# integrated_app.py - small UI/API integration skeleton
from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

HTML = """
<h2>AI Knowledge Assistant</h2>
<form id="askForm">
  <input id="question" placeholder="Ask a question" required>
  <button>Submit</button>
</form>
<pre id="result"></pre>
<script>
document.getElementById("askForm").onsubmit = async (e) => {
  e.preventDefault();
  const question = document.getElementById("question").value;
  const response = await fetch("/api/ask", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({question})
  });
  const data = await response.json();
  document.getElementById("result").textContent =
    data.answer || data.error;
};
</script>
"""


def generate_answer(question):
    # Replace this placeholder with the integrated RAG + LLM
    # pipeline. Keep API keys and provider calls on the server.
    return "Received your question: " + question


@app.route("/")
def home():
    return render_template_string(HTML)


@app.route("/api/ask", methods=["POST"])
def ask():
    data = request.get_json(silent=True) or {}
    question = data.get("question", "")
    if not isinstance(question, str) or not question.strip():
        return jsonify({"error": "A question is required"}), 400
    try:
        answer = generate_answer(question.strip())
        return jsonify({"answer": answer, "sources": []})
    except Exception:
        # Log technical details securely on the server.
        return jsonify({"error": "The AI service is temporarily unavailable"}), 500


if __name__ == "__main__":
    app.run(debug=True)
