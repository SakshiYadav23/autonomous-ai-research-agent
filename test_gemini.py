
from google import genai
from config import GEMINI_API_KEY, GEMINI_MODEL

# Connect to Gemini
client = genai.Client(api_key=GEMINI_API_KEY)

# Send a simple test prompt
response = client.models.generate_content(
    model=GEMINI_MODEL,
    contents="Say hello in one short sentence."
)

# Print Gemini's response
print("Gemini response:")
print(response.text)

