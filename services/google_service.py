import os
import json
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials


SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets"
]


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CLIENT_SECRET_FILE = os.path.join(
    BASE_DIR,
    "client_secret.json"
)

TOKEN_FILE = os.path.join(
    BASE_DIR,
    "config",
    "google_token.json"
)


def connect_google():

    creds = None

    # Load previous login
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(
            TOKEN_FILE,
            SCOPES
        )

    # First time login
    if not creds or not creds.valid:

        flow = InstalledAppFlow.from_client_secrets_file(
            CLIENT_SECRET_FILE,
            SCOPES
        )

        creds = flow.run_local_server(
            port=0
        )

        os.makedirs(
            os.path.dirname(TOKEN_FILE),
            exist_ok=True
        )

        with open(TOKEN_FILE, "w") as token:
            token.write(
                creds.to_json()
            )

    return creds