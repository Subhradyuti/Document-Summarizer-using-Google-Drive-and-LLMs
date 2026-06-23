from groq import Groq
from app.config import GROQ_API_KEY, GROQ_MODEL, SUMMARY_BULLET_POINTS
import time
import json

client = Groq(api_key=GROQ_API_KEY)

# Groq works best with limited input size
MAX_CHARS = 12000

# Retry configuration
MAX_RETRIES = 3
RETRY_DELAY = 2  # seconds

# Define the summarization tool as JSON schema
SUMMARIZATION_TOOL = {
    "type": "function",
    "function": {
        "name": "generate_summary",
        "description": "Generate a structured bullet point summary of a document",
        "parameters": {
            "type": "object",
            "properties": {
                "summary_points": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": f"An array of {SUMMARY_BULLET_POINTS} concise bullet points summarizing the document. Each point should be a complete sentence highlighting key facts, findings, or important information."
                },
                "document_type": {
                    "type": "string",
                    "description": "The type of document (e.g., research paper, policy, report, article)"
                }
            },
            "required": ["summary_points"]
        }
    }
}


def summarize_text(text: str, retry_count: int = 0) -> str:
    """
    Summarize text using Groq LLM with function calling approach.
    Returns a bullet-point formatted summary.
    """
    if not text or not text.strip():
        return "• No content available"

    # Trim very large documents to avoid token limits
    clean_text = text.strip()
    if len(clean_text) > MAX_CHARS:
        clean_text = clean_text[:MAX_CHARS] + "..."

    # System prompt - defines the AI's role
    system_prompt = """You are a professional document summarization assistant specializing in creating structured, bullet-point summaries.
Your summaries are clear, concise, and highlight the most important information from documents.
Always use the generate_summary function to structure your response in bullet points."""

    # User prompt - the specific task
    user_prompt = f"""Analyze the following document and generate a structured summary:

Document:
{clean_text}

Requirements:
- Create {SUMMARY_BULLET_POINTS} bullet points
- Each bullet point should be a complete, standalone sentence
- Focus on key facts, findings, main arguments, and important details
- Be specific and informative
- Avoid redundancy
- Write in professional English"""

    try:
        # Call Groq API with function calling
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            tools=[SUMMARIZATION_TOOL],
            tool_choice="auto",
            temperature=0.3,
            max_tokens=800
        )

        # Extract the response
        message = response.choices[0].message

        # Check if the model used the function
        if message.tool_calls:
            # Extract function arguments
            tool_call = message.tool_calls[0]
            function_args = json.loads(tool_call.function.arguments)
            summary_points = function_args.get("summary_points", [])
            
            if summary_points and len(summary_points) > 0:
                # Format as bullet points
                formatted_summary = "\n".join([f"• {point.strip()}" for point in summary_points])
                return formatted_summary
            else:
                return "• No summary generated"
        
        # Fallback: if model didn't use function, try to extract bullet points from content
        elif message.content:
            content = message.content.strip()
            
            # Check if content already has bullet points
            if "•" in content or "-" in content or content.startswith("*"):
                # Clean up existing bullet points
                lines = content.split("\n")
                formatted_lines = []
                for line in lines:
                    line = line.strip()
                    if line:
                        # Remove existing bullets and add consistent formatting
                        line = line.lstrip("•-*").strip()
                        if line:
                            formatted_lines.append(f"• {line}")
                
                return "\n".join(formatted_lines) if formatted_lines else "• No summary available"
            else:
                # Convert paragraph to single bullet
                return f"• {content}"
        
        else:
            return "• No response from AI"

    except Exception as e:
        error_message = str(e)
        
        # Handle rate limiting (503 - service unavailable)
        if "503" in error_message or "unavailable" in error_message.lower():
            if retry_count < MAX_RETRIES:
                print(f"[RETRY {retry_count + 1}/{MAX_RETRIES}] Groq API unavailable, retrying in {RETRY_DELAY}s...")
                time.sleep(RETRY_DELAY * (retry_count + 1))
                return summarize_text(text, retry_count + 1)
            else:
                return "• AI service temporarily unavailable - please try again later"
        
        # Handle rate limiting (429 - too many requests)
        if "429" in error_message or "rate" in error_message.lower():
            if retry_count < MAX_RETRIES:
                print(f"[RETRY {retry_count + 1}/{MAX_RETRIES}] Rate limited, retrying in {RETRY_DELAY * 2}s...")
                time.sleep(RETRY_DELAY * 2)
                return summarize_text(text, retry_count + 1)
            else:
                return "• API rate limit exceeded - please try again later"
        
        # Generic error
        return f"• [Summarization failed] {error_message}"
