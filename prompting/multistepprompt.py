# we will create multi step prompting in the class 

import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()
MODEL = os.getenv("DEFAULT_MODEL")
MAX_TOKEN = 1024
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

prompt = """
Generate a help guide for 33 year old Senior software Engineer releated to Android. this guide will support him in transition difficult time. 
Step 1 : conside AI times (or technology shift in IT firm)
Step 2 : Age Factor in IT industry 
Step 3 : Time for high pressure job, connecting family, upscaling and time for himshelf to remain sane in this time 
Step 4 : Freedom, Money and peace of Mind 
Steo 5 : give example 
"""


client = OpenAI(api_key=OPENAI_API_KEY)

response = client.chat.completions.create(
    model= MODEL,
   messages=[{"role":"user","content":prompt}],
           max_completion_tokens= MAX_TOKEN
)

print(f"{response.choices[0].message.content}")