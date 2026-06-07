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

# Define a multi-line prompt to classify sentiment
Zero_shot_prompt = """ rate below comment fom 1 for bad and 5 to excellent:
1. Unbelievably good!
2. Shoes fell apart on the second use.
3. The shoes look nice, but they aren't very comfortable.
4. Can't wait to show them off!"""

one_shot_prompt = """Classify sentiment as 1-5 (negative to positive):
1. love these! = 5
2. Unbelievably good! 5
3. Shoes fell apart on the second use. 1
4. The shoes look nice, but they aren't very comfortable. 2
5. Can't wait to show them off! 5"""

# Add the final example
few_shot_prompt = """Classify sentiment as 1-5 (negative to positive):
1. Comfortable, but not very pretty = 2
2. Love these! = 5
3. Unbelievably good! = 
4. Shoes fell apart on the second use. = 
5. The shoes look nice, but they aren't very comfortable. = 
6. Can't wait to show them off! = """

openClient = OpenAI(api_key=OPENAI_API_KEY)
response = openClient.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role":"user","content":few_shot_prompt}],
    max_tokens= MAX_TOKEN_ALLOWED
)

print(f"{response.choices[0].message.content}")