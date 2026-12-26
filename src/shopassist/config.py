
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

COHERE_API_KEY = os.getenv("COHERE_API_KEY")

MODEL_NAME = os.getenv(
    "MODEL_NAME",
    "command-a-03-2025"
)

CHROMA_PATH = Path(
    os.getenv("CHROMA_PATH", str(DATA_DIR / "chroma_db"))
)

if not COHERE_API_KEY:
    raise ValueError(
        "COHERE_API_KEY is missing. Add it to your .env file."
    )

CHROMA_PATH.mkdir(parents=True, exist_ok=True)
