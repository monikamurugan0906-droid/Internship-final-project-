# extract_summarize.py
# Install: pip install pymupdf
import fitz
import json


def extract_pdf_text(file_path):
    text_parts = []
    with fitz.open(file_path) as pdf:
        for page_number, page in enumerate(pdf, start=1):
            page_text = page.get_text("text")
            text_parts.append(
                f"PAGE {page_number}\n{page_text}"
            )
    return "\n".join(text_parts)


def build_analysis_request(document_text):
    return {
        "task": "Summarize the document and extract key details.",
        "required_fields": [
            "document_title",
            "main_topic",
            "key_points",
            "important_dates",
            "action_items"
        ],
        "instruction": (
            "Use only the supplied document. "
            "Use null or an empty list when a field is absent. "
            "Return valid JSON."
        ),
        "document_text": document_text[:12000]
    }


if __name__ == "__main__":
    text = extract_pdf_text("sample.pdf")
    request_data = build_analysis_request(text)
    print(json.dumps(request_data, indent=2))
    # Send request_data to your selected LLM API.
    # Validate the model's JSON before saving the final result.
