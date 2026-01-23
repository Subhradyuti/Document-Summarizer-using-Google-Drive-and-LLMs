import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# =========================
# API KEYS
# =========================
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is not set in .env file")

# =========================
# GOOGLE DRIVE CONFIG
# =========================

GOOGLE_SCOPES = [
    "https://www.googleapis.com/auth/drive.readonly",
    "https://www.googleapis.com/auth/drive.file"
]

GOOGLE_DRIVE_FOLDER_ID = "12O4tTfb-3AI2993f0hP6AL1qJ-mxli1b"

# =========================
# APP SETTINGS
# =========================
APP_NAME = "Document Summarizer via Google Drive"
SUMMARY_SENTENCE_RANGE = "4-5"
