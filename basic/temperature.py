from openai import OpenAI
# Life: where hope comes in messy packages, tears teach us the best lessons,
# creation often looks like a toddler with finger paints, and every error is just a quirky invitation to find a solution.
# So grab your biggest dreams and a sense of humor because the road ahead might be bumpy, but at least it’s not boring!" 😄✨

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
NORMAL_TEMPERATURE = 1
HOT_TEMPERATURE = 0
COLD_TEMPERATURE = 2


prompt = """
Sell life := hopefull but messy, tears but learning, creation but errors, errors but solutions .. get some crazy line .. make motivational and funny
"""

openAiClient = OpenAI(api_key=OPENAI_API_KEY)
completionsResponse = openAiClient.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role":"user","content":prompt}],
    max_completion_tokens= MAX_TOKEN_ALLOWED,
    temperature=NORMAL_TEMPERATURE
)

print(f"{completionsResponse.choices[0].message.content}")