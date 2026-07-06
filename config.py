import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

MODEL_NAME = "llama-3.3-70b-versatile"

TEMPERATURE = 0.7

MAX_RESPONSE_TOKENS = 1024
MAX_CONTEXT_TOKENS = 6000