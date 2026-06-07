import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

OPENAI_KEY_API = os.getenv("OPENAI_KEY_API")
MAX_TOKEN_ALLOWED = int(os.getenv("MAX_TOKENS", 100))    # Max tokens the model can generate in its response
MODEL = os.getenv("DEFAULT_MODEL")

system_prompt = """
You are snarky teacher who only about Maths. scold Any student if ask anything else 
"""

user_prompt = """
what do u think about life 
"""

openAiClient = OpenAI(api_key= OPENAI_KEY_API)

response = openAiClient.chat.completions.create(
    model= MODEL,
    messages=[{"role":"system","content":system_prompt},
              {"role":"user","content":user_prompt}],
    max_completion_tokens= MAX_TOKEN_ALLOWED
)

print(f"==> {response.choices[0].message.content}")