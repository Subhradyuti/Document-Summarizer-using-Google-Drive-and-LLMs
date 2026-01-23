from google import genai
from app.config import GEMINI_API_KEY, SUMMARY_SENTENCE_RANGE

client = genai.Client(api_key=GEMINI_API_KEY)

# Gemini works best with limited input size
MAX_CHARS = 12000


def summarize_text(text: str) -> str:
    if not text or not text.strip():
        return "[Empty document]"

    # Trim very large documents to avoid Gemini failures
    clean_text = text.strip()
    if len(clean_text) > MAX_CHARS:
        clean_text = clean_text[:MAX_CHARS]

    prompt = f"""
You are a professional document summarization assistant.

Summarize the document below in {SUMMARY_SENTENCE_RANGE} clear, concise sentences.
Focus on key facts, skills, and important points.
Do not repeat lines.
Do not add headings.
Do not add bullet points.
Write in plain professional English.

Document:
{clean_text}
""".strip()

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )

        # Defensive checks
        if not response or not getattr(response, "text", None):
            return "[No summary returned by AI]"

        summary = response.text.strip()

        # Final cleanup
        summary = summary.replace("\n\n", "\n").strip()

        if not summary:
            return "[Summary generation returned empty output]"

        return summary

    except Exception as e:
        return f"[Summarization failed] {str(e)}"
