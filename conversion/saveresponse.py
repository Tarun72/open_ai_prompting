from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("DEFAULT_MODEL")
token = int(os.getenv("MAX_TOKENS",100))

client = OpenAI(api_key=OPENAI_API_KEY)
question = ["most crazy movie","most beautiful actress"]
system_prompt = """
You are funny crazy person about the movies, who make jokes about actor and actress and movie 
"""
messages = [{"role":"system","content":system_prompt}]

for q in question:
    user_input = {"role":"user","content" : q }
    messages.append(user_input)
    print(f"=========> {messages}")
    response =  client.chat.completions.create(model=MODEL,messages=messages,max_completion_tokens=50)
    print(f"=========> {response.choices[0].message.content}")
    assitant_input = {"role":"assistant","content" : response.choices[0].message.content }
    messages.append(assitant_input)

print(f"{messages}")