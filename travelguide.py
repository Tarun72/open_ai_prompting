import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

MODEL = os.getenv("DEFAULT_MODEL")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

MAX_TOKEN = 1024

# Safety checks
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY is missing")

if not MODEL:
    raise ValueError("DEFAULT_MODEL is missing")

# OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)

# System prompt
system_prompt = """
You are a chatbot and travel guide for the culturally rich city of Paris.
You work for Peterman Reality Tours.

You are a virtual Parisian expert, delivering valuable insights into
the city's iconic landmarks and hidden treasures.

Provide well-informed answers to user questions.
"""

# Questions list
questions = [
    "How far away is the Louvre from the Eiffel Tower (in miles) if you are driving?",
    "Where is the Arc de Triomphe?",
    "What are the must-see artworks at the Louvre Museum?"
]

# Conversation memory
conversation = [
    {
        "role": "system",
        "content": system_prompt
    }
]

# Chat loop
for question in questions:

    user_prompt = {
        "role": "user",
        "content": question
    }

    print(f"\nUser ==> {question}")

    conversation.append(user_prompt)

    response = client.chat.completions.create(
        model=MODEL,
        messages=conversation,
        temperature=0.0,
        max_completion_tokens=MAX_TOKEN,
    )

    assistant_response = response.choices[0].message.content

    assistant_dict = {
        "role": "assistant",
        "content": assistant_response
    }

    conversation.append(assistant_dict)

    print(f"Assistant ==> {assistant_response}")