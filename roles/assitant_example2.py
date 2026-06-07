from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL")
MAX_TOKEN = int(os.getenv("MAX_TOKEN",100))
client = OpenAI(api_key= OPENAI_API_KEY)

response = client.chat.completions.create(
   model="gpt-4o-mini",
   # Add in the extra examples and responses
   messages=[
       {"role": "system", "content": "You are a helpful Geography tutor that generates concise summaries for different countries."},
       {"role": "user", "content": "Give me a quick summary of Portugal."},
       {"role": "assistant", "content": "Portugal is a country in Europe that borders Spain. The capital city is Lisboa."},
       {"role": "user", "content": "Give me a quick summary of budepest."},
       {"role": "assistant", "content": "Budapest is the capital city of Hungary, split by the Danube River into two parts: Buda and Pest. Known for its stunning architecture, including the Parliament Building and Buda Castle, it boasts rich history, vibrant culture, and thermal baths. Budapest is also famous for its cafés and nightlife, making it a popular destination for tourists.."},
       {"role": "user", "content": "Give me a quick summary of delhi."},
       {"role": "assistant", "content": "Delhi, the capital of India, is a union territory and one of the country's largest cities. It encompasses a rich history, showcasing a blend of modern and ancient architecture, including landmarks like the India Gate and the Red Fort. Delhi serves as a political, cultural, and economic center and is known for its diverse population, vibrant street food, and bustling markets. The city also plays a vital role in transportation, being a major hub in the region."},
       {"role": "user", "content": "Mumbai"},
       {"role": "assistant", "content": "Mumbai, formerly known as Bombay, is the capital city of the Indian state of Maharashtra. It is the most populous city in India and serves as the country's financial and entertainment hub. Mumbai is known for its bustling economy, diverse culture, and landmarks such as the Gateway of India, Marine Drive, and the Bollywood film industry. The city's vibrant atmosphere is shaped by its rich history, colonial architecture, and vibrant street life."},
       {"role": "user", "content": "Give me a quick summary of Greece."}
   ]
)

print(response.choices[0].message.content)