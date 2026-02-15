import os.path
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from config import TIMEZONE

SCOPES = ["https://www.googleapis.com/auth/calendar"]


def get_credentials():
    creds = None

    if os.path.exists("token.json") and os.path.getsize("token.json") > 0:
        try:
            creds = Credentials.from_authorized_user_file("token.json", SCOPES)
        except Exception:
            creds = None

    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file(
            "credentials.json", SCOPES
        )
        creds = flow.run_local_server(port=0)

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    return creds


def create_calendar_event(event_data):
    creds = get_credentials()
    service = build("calendar", "v3", credentials=creds)

    event = {
        "summary": event_data["title"],
        "location": event_data.get("location", ""),
        "start": {
            "dateTime": event_data["start_time"],
            "timeZone": TIMEZONE,
        },
        "end": {
            "dateTime": event_data["end_time"],
            "timeZone": TIMEZONE,
        },
    }

    service.events().insert(calendarId="primary", body=event).execute()
