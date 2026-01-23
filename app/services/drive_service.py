import io
import os
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials

from app.config import GOOGLE_SCOPES, GOOGLE_DRIVE_FOLDER_ID

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CREDENTIALS_PATH = os.path.join(BASE_DIR, "credentials", "credentials.json")
TOKEN_PATH = os.path.join(BASE_DIR, "credentials", "token.json")



def get_drive_service():
    """
    Authenticate user via OAuth2 and return Google Drive service client.
    """
    creds = None

    # Load existing token if available
    if os.path.exists(TOKEN_PATH):
        creds = Credentials.from_authorized_user_file(
            TOKEN_PATH, GOOGLE_SCOPES
        )

    # If no valid credentials, start OAuth flow
    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file(
            CREDENTIALS_PATH, GOOGLE_SCOPES
        )
        creds = flow.run_local_server(port=0)

        # Save token for future use
        with open(TOKEN_PATH, "w") as token:
            token.write(creds.to_json())

    return build("drive", "v3", credentials=creds)


def list_files(service):
    query = (
        f"'{GOOGLE_DRIVE_FOLDER_ID}' in parents and trashed=false"
    )

    # Step 1: List ALL files in folder (no mime filter) – to see if PDF is visible at all
    print("\n=== DEBUG: ALL files in folder (no mime filter) ===")
    response_all = service.files().list(
        q=query,
        fields="files(id, name, mimeType, size)"
    ).execute()
    all_files = response_all.get("files", [])
    if not all_files:
        print("→ No files at all! Wrong folder ID or no access.")
    else:
        for f in all_files:
            print(f"File: {f['name']} | mime: {f.get('mimeType', 'MISSING')} | size: {f.get('size', 'unknown')} bytes")

    # Step 2: Your original filtered query
    print("\n=== DEBUG: Filtered query (PDF/DOCX/TXT/Google Docs) ===")
    query_filtered = (
        f"'{GOOGLE_DRIVE_FOLDER_ID}' in parents and ("
        "mimeType='application/pdf' or "
        "mimeType='application/vnd.openxmlformats-officedocument.wordprocessingml.document' or "
        "mimeType='text/plain' or "
        "mimeType='application/vnd.google-apps.document'"
        ") and trashed=false"
    )
    response = service.files().list(
        q=query_filtered,
        fields="files(id, name, mimeType, size)"
    ).execute()
    files = response.get("files", [])
    print("Filtered files found:", files)
    print(f"Total after filter: {len(files)}")

    return files


def download_file(service, file_id, mime_type):
    file_stream = io.BytesIO()

    if mime_type == "application/vnd.google-apps.document":
        request = service.files().export_media(
            fileId=file_id,
            mimeType="text/plain"
        )
    else:
        request = service.files().get_media(fileId=file_id)

    downloader = MediaIoBaseDownload(file_stream, request)
    done = False

    while not done:
        _, done = downloader.next_chunk()

    file_stream.seek(0)
    return file_stream

def get_drive_service():
    creds = None

    print("[DEBUG] Checking token file:", TOKEN_PATH)
    if os.path.exists(TOKEN_PATH):
        print("[DEBUG] Token exists - loading...")
        creds = Credentials.from_authorized_user_file(TOKEN_PATH, GOOGLE_SCOPES)
    else:
        print("[DEBUG] No token file - starting new OAuth flow")

    if not creds or not creds.valid:
        print("[DEBUG] Starting OAuth flow...")
        flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_PATH, GOOGLE_SCOPES)
        creds = flow.run_local_server(port=0)
        print("[DEBUG] OAuth completed - saving new token")
        with open(TOKEN_PATH, "w") as token:
            token.write(creds.to_json())

    return build("drive", "v3", credentials=creds)