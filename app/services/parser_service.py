import fitz  # PyMuPDF
import docx
import io


def parse_pdf(file_stream: io.BytesIO) -> str:
    """
    Extract text from a PDF stream using PyMuPDF (fitz).
    Returns error message if file is invalid/small/corrupted.
    """
    file_stream.seek(0)  # Ensure we start from beginning

    raw_bytes = file_stream.read()
    print(f"[DEBUG PDF] Stream size: {len(raw_bytes)} bytes")

    if len(raw_bytes) < 200:
        return f"[PDF skipped] File too small or invalid (size: {len(raw_bytes)} bytes) - likely empty or corrupted"

    try:
        with fitz.open(stream=raw_bytes, filetype="pdf") as doc:
            if doc.page_count == 0:
                return "[PDF has no pages]"

            text_parts = []
            for page in doc:
                page_text = page.get_text("text")
                if page_text.strip():
                    text_parts.append(page_text)

            full_text = "\n".join(text_parts).strip()

            if not full_text:
                return "[PDF contains no extractable text] (possibly image-only / scanned)"

            return full_text

    except Exception as e:
        return f"[PDF parsing failed] {type(e).__name__}: {str(e)}"


def parse_docx(file_stream: io.BytesIO) -> str:
    """
    Extract text from DOCX stream using python-docx.
    """
    file_stream.seek(0)

    try:
        document = docx.Document(file_stream)
        paragraphs = [p.text.strip() for p in document.paragraphs if p.text.strip()]
        return "\n".join(paragraphs)
    except Exception as e:
        return f"[DOCX parsing failed] {type(e).__name__}: {str(e)}"


def parse_txt(file_stream: io.BytesIO) -> str:
    """
    Extract text from plain text stream.
    """
    file_stream.seek(0)

    try:
        content = file_stream.read().decode("utf-8", errors="replace").strip()
        return content
    except Exception as e:
        return f"[TXT parsing failed] {type(e).__name__}: {str(e)}"


def extract_text(filename: str, file_stream: io.BytesIO) -> str:
    """
    Main entry point: dispatch to correct parser based on filename extension.
    """
    if not filename or not isinstance(file_stream, io.BytesIO):
        return "[Invalid input] Missing filename or stream"

    filename_lower = filename.lower().strip()
    print(f"[DEBUG] Extracting file: {filename} (detected type: {filename_lower})")

    if filename_lower.endswith(".pdf"):
        return parse_pdf(file_stream)

    elif filename_lower.endswith((".docx", ".doc")):
        return parse_docx(file_stream)

    elif filename_lower.endswith(".txt"):
        return parse_txt(file_stream)

    else:
        print(f"[SKIP] Unsupported file extension: {filename}")
        return f"[Unsupported format] {filename}"


# Optional: helper to test parsing locally (you can remove later)
if __name__ == "__main__":
    # Example usage for local testing
    print("This is parser_service.py - no automatic test run.")
    # Uncomment to test with a real file:
    # with open("sample.pdf", "rb") as f:
    #     stream = io.BytesIO(f.read())
    #     print(extract_text("sample.pdf", stream))