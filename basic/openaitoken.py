from openai import OpenAI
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


# ─────────────────────────────────────────────
# Cost Calculator
# ─────────────────────────────────────────────

def tokenPriceCalculation(response):
    """
    Calculates and prints the API call cost based on actual token usage.

    Pricing (gpt-4o-mini as of 2024):
      - Input  : $0.15  per 1M tokens
      - Output : $0.60  per 1M tokens

    Args:
        response: The ChatCompletion object returned by the OpenAI API.
    """

    # Price per individual token (converted from per-million rate)
    input_token_price  = 0.15 / 1_000_000
    output_token_price = 0.60 / 1_000_000

    # Extract actual token counts from the API response
    # prompt_tokens     → tokens used by your input message(s)
    # completion_tokens → tokens used by the model's reply
    total_input_token  = response.usage.prompt_tokens
    total_output_token = response.usage.completion_tokens

    # Total cost = (input tokens × input price) + (output tokens × output price)
    cost = (input_token_price * total_input_token) + (output_token_price * total_output_token)

    print(f"Total cost in dollars: ${cost:.8f}")


# ─────────────────────────────────────────────
# OpenAI Client Setup
# ─────────────────────────────────────────────

# Initialize the OpenAI client with your API key
openAIClient = OpenAI(api_key=OPENAI_API_KEY)


# ─────────────────────────────────────────────
# API Call
# ─────────────────────────────────────────────

response = openAIClient.chat.completions.create(
    model="gpt-4o-mini",                  # Model to use for the completion
    messages=[
        {
            "role": "user",               # 'user' = message from the human side
            "content": "which series dialogue is say my name"
        }
    ],
    max_completion_tokens=MAX_TOKEN_ALLOWED   # Caps response length to control cost
)

# Calculate and display the cost of this API call
tokenPriceCalculation(response)

print(response.choices[0].message.content)
