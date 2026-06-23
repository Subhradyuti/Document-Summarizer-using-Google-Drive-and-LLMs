import io
import os
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials

from app.config import GOOGLE_SCOPES

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CREDENTIALS_PATH = os.path.join(BASE_DIR, "credentials", "credentials.json")
TOKEN_PATH = os.path.join(BASE_DIR, "credentials", "token.json")



def get_drive_service(access_token=None):
    """
    Authenticate user via OAuth2 and return Google Drive service client.
    If access_token is provided (from frontend), use it directly.
    Otherwise, fall back to server-side OAuth flow.
    """
    if access_token:
        # Use access token from frontend (browser OAuth)
        from google.oauth2.credentials import Credentials as OAuth2Credentials
        creds = OAuth2Credentials(token=access_token)
        return build("drive", "v3", credentials=creds)
    
    # Fallback: Server-side OAuth flow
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


def list_folders(service, parent_id='root'):
    """
    List all folders accessible to the user.
    If parent_id is provided, list folders within that parent.
    """
    query = f"mimeType='application/vnd.google-apps.folder' and trashed=false"
    
    if parent_id and parent_id != 'root':
        query += f" and '{parent_id}' in parents"
    
    try:
        response = service.files().list(
            q=query,
            fields="files(id, name, mimeType, modifiedTime)",
            orderBy="name",
            pageSize=100
        ).execute()
        
        folders = response.get("files", [])
        return folders
    except Exception as e:
        print(f"Error listing folders: {e}")
        return []


def list_files_in_folder(service, folder_id):
    """
    List PDF, DOCX, TXT, and Google Docs files in a specific folder.
    """
    query = (
        f"'{folder_id}' in parents and ("
        "mimeType='application/pdf' or "
        "mimeType='application/vnd.openxmlformats-officedocument.wordprocessingml.document' or "
        "mimeType='text/plain' or "
        "mimeType='application/vnd.google-apps.document'"
        ") and trashed=false"
    )
    
    try:
        response = service.files().list(
            q=query,
            fields="files(id, name, mimeType, size, modifiedTime)",
            orderBy="name"
        ).execute()
        
        files = response.get("files", [])
        print(f"[DEBUG] Found {len(files)} files in folder {folder_id}")
        for f in files:
            print(f"  → {f['name']} | {f.get('mimeType', 'unknown')} | {f.get('size', 'N/A')} bytes")
        
        return files
    except Exception as e:
        print(f"Error listing files: {e}")
        return []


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

# Removed duplicate function - see get_drive_service above