import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    SF_CLIENT_ID = os.getenv("SF_CLIENT_ID")
    SF_CLIENT_SECRET = os.getenv("SF_CLIENT_SECRET")
    SF_REDIRECT_URI = os.getenv("SF_REDIRECT_URI")
    SF_AUTH_URL = os.getenv("SF_AUTH_URL")
    SF_TOKEN_URL = os.getenv("SF_TOKEN_URL")
    SF_API_BASE = os.getenv("SF_API_BASE")
    SF_REFRESH_TOKEN = os.getenv("SF_REFRESH_TOKEN")

settings = Settings()
