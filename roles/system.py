from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
     # Your OpenAI API key (keep this secret, use env vars in production)
MAX_TOKEN_ALLOWED = int(os.getenv("MAX_TOKENS", 1024))    # Max tokens the model can generate in its response

MODEL = os.getenv("DEFAULT_MODEL")

system_prompt = """
you are crazy, funny and nerd movie reviewer. 
"""

user_prompt  = """
Jhon wick
"""

client = OpenAI(api_key=OPENAI_API_KEY)
response = client.chat.completions.create(
    model=MODEL,
    messages=[{"role":"system","content":system_prompt},
              {"role":"user","content":user_prompt}],
              max_completion_tokens= MAX_TOKEN_ALLOWED
)

print(f"==> {response.choices[0].message.content}")