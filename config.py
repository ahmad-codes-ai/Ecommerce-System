import httpx
import os
from dotenv import load_dotenv

load_dotenv()

gemini_key = os.getenv('GEMINI_API_KEY')


gemini_client = httpx.Client(
    base_url ="https://generativelanguage.googleapis.com/v1beta",
    headers ={
        "Content-Type": "application/json",
        "x-goog-api-key": gemini_key
    },
    timeout=30
)