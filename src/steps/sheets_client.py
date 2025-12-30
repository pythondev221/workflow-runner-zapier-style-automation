from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]


def get_sheets_service(profile: Dict[str, Any]):
    google_cfg = (profile or {}).get("google") or {}
    credentials_path = google_cfg.get("credentials_path", "credentials.json")
    token_path = google_cfg.get("token_path", "token.json")

    cred_file = Path(credentials_path)
    if not cred_file.exists():
        raise FileNotFoundError(
            f"Google credentials file not found: {cred_file}. "
            f"Download OAuth Desktop credentials and save as credentials.json in project root."
        )

    token_file = Path(token_path)
    creds = None

    if token_file.exists():
        creds = Credentials.from_authorized_user_file(str(token_file), SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(str(cred_file), SCOPES)
            creds = flow.run_local_server(port=0)

        token_file.write_text(creds.to_json(), encoding="utf-8")

    return build("sheets", "v4", credentials=creds)
