import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

LLM_MODEL = "gpt-4o-mini"
EMBED_MODEL = "text-embedding-3-large"
VISION_MODEL = "gpt-4.1-mini"
# Backwards-compatible name expected by some modules
MODEL_LLM = LLM_MODEL
