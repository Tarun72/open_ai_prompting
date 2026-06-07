# Import the OpenAI class from the official openai Python library
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()  # reads .env file automatically
# ─────────────────────────────────────────────
# Configuration
# ─────────────────────────────────────────────

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
     # Your OpenAI API key (keep this secret, use env vars in production)
MAX_TOKEN_ALLOWED = int(os.getenv("MAX_TOKENS", 1024))    # Max tokens the model can generate in its response

# Create a reusable client object authenticated with your API key
# All API calls will be made through this client instance
client = OpenAI(api_key=OPENAI_API_KEY)

# Send a request to the Chat Completions endpoint
# - model: which AI model to use (gpt-4o-mini is fast and cost-effective)
# - messages: the conversation history as a list of dicts
#   - "role": who is speaking — "user", "assistant", or "system"
#   - "content": the actual message text
chatResult = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "Say My name"}]
)

# Print the full raw response object — shows model name, usage stats, and all content
# Useful for debugging to inspect everything OpenAI returned
print(f"result from chat gtp {chatResult}")
print("-------------------------------------------")

# Print the list of response choices (usually just one)
# OpenAI can return multiple choices if you set n > 1 in the request
print(f"result from chat gtp {chatResult.choices}")
print("-------------------------------------------")

# Access the first choice's message object
# Contains two fields: role ("assistant") and content (the reply text)
print(f"result from chat gtp {chatResult.choices[0].message}")
print("-------------------------------------------")

# Extract just the reply text string — this is what you'd use in a real app
# This is the final output from the model
print(f"result from chat gtp {chatResult.choices[0].message.content}")
print("-------------------------------------------")
