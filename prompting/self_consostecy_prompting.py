import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()
MODEL = os.getenv("DEFAULT_MODEL")
MAX_TOKEN = 500
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

self_consistency_instruction = """
Imagine three completely independent experts who
reason differently are answering this question. The final answer is obtained by
majority vote. The question is: 
"""

chain_of_thought_instruction ="""
Think in step by step manner where personal working on each area of life
"""

problem_to_solve = """
Person needs to earn money and save money for future, give time to family, find himself in the process and upskill in his field. 
suggest book on each topic
"""



client = OpenAI(api_key=OPENAI_API_KEY)

response = client.chat.completions.create(
    model= MODEL,
   messages=[{"role":"user","content":self_consistency_instruction + problem_to_solve}],
           max_completion_tokens= MAX_TOKEN
)

print(f"{response.choices[0].message.content}")