from dataclasses import dataclass
from dotenv import load_dotenv
import os

load_dotenv()

@dataclass
class Config:
    gemini_model: str = os.getenv("GEMINI_BASE_MODEL")
    gemini_url: str = os.getenv("GEMINI_BASE_URL")
    gemini_api: str = os.getenv("GEMINI_API_KEY")
    database_url: str = os.getenv("DATABASE_URL")
