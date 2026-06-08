from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

Google_Scopes = [
    "https://www.googleapis.com/auth/calendar",
    "https://www.googleapis.com/auth/tasks",
]

def authorize():
    """Authorize the user to access the Google Calendar API."""
    if not Path('credentials.json').exists():
        raise FileNotFoundError("credentials.json not found in the current directory")
    creds = None
    
    if Path("token.json").exists():
        creds = Credentials.from_authorized_user_file("token.json", Google_Scopes)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", Google_Scopes)
            creds = flow.run_local_server(port=0)
            with open("token.json", "w") as token:
                token.write(creds.to_json())
    return creds