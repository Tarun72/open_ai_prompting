from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL")
MAX_TOKEN = int(os.getenv("MAX_TOKEN",100))

client = OpenAI(api_key= OPENAI_API_KEY)
response = client.chat.completions.create(
    model= DEFAULT_MODEL,
    messages=[ {"role": "system", "content": "You are a helpful Geography tutor that generates concise summaries for different countries."},
        {"role":"user","content":"Give me a quick summary of Portugal"},
       {"role":"assistant","content":"Portugal is a country in Europe that borders Spain. The capital city is Lisboa."},
        {"role": "user", "content": "Give me a quick summary of Greece."}]
)

print(f"{response.choices[0].message.content}")
