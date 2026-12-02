
import os
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

# Get Gemini API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Gemini model name
GEMINI_MODEL = "gemini-3.5-flash-lite"

# Check whether API key is available
if not GEMINI_API_KEY:
    raise ValueError("Gemini API key not found. Check your .env file.")
