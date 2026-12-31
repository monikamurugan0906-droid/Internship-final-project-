# app.py - provider-neutral example; set the endpoint and payload
# according to the LLM provider's current API documentation.
import os
import requests
from flask import Flask, request, render_template_string

app = Flask(__name__)
API_KEY = os.getenv("LLM_API_KEY")
API_URL = os.getenv("LLM_API_URL")

PAGE = """
<h2>Study Assistant</h2>
<form method="post">
  <textarea name="question" required
    placeholder="Enter your question"></textarea>
  <button type="submit">Ask</button>
</form>
{% if answer %}<h3>Answer</h3><p>{{ answer }}</p>{% endif %}
{% if error %}<p>{{ error }}</p>{% endif %}
"""


@app.route("/", methods=["GET", "POST"])
def home():
    answer, error = "", ""
    if request.method == "POST":
        question = request.form.get("question", "").strip()
        if not question:
            error = "Please enter a question."
        elif not API_KEY or not API_URL:
            error = "Configure LLM_API_KEY and LLM_API_URL first."
        else:
            prompt = (
                "Role: helpful study assistant.\n"
                "Task: answer the user's question clearly.\n"
                "Context: beginner-level explanation.\n"
                "Format: short explanation with numbered steps if useful.\n"
                f"Question: {question}"
            )
            try:
                # Adapt headers and JSON body to your provider.
                response = requests.post(
                    API_URL,
                    headers={"Authorization": f"Bearer {API_KEY}"},
                    json={"prompt": prompt},
                    timeout=30
                )
                response.raise_for_status()
                data = response.json()
                answer = data.get("answer", str(data))
            except requests.RequestException as exc:
                error = f"API request failed: {exc}"
    return render_template_string(PAGE, answer=answer, error=error)


if __name__ == "__main__":
    app.run(debug=True)
