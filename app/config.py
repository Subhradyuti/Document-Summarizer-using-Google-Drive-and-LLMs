import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# =========================
# API KEYS
# =========================
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is not set in .env file")

# =========================
# GOOGLE DRIVE CONFIG
# =========================

GOOGLE_SCOPES = [
    "https://www.googleapis.com/auth/drive.readonly",
    "https://www.googleapis.com/auth/drive.metadata.readonly"
]

# OAuth2 Configuration
GOOGLE_OAUTH_CLIENT_ID = os.getenv("GOOGLE_OAUTH_CLIENT_ID")
GOOGLE_OAUTH_API_KEY = os.getenv("GOOGLE_OAUTH_API_KEY")

# =========================
# LLM SETTINGS
# =========================
GROQ_MODEL = "llama-3.3-70b-versatile"  # Fast and powerful
SUMMARY_BULLET_POINTS = "5-10"  # Number of bullet points for summary
