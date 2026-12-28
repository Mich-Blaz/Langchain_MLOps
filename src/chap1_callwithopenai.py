from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(
    api_key=os.getenv("LITELLM_SECRET_KEY", "sk-..."),
    base_url=os.getenv("LITELLM_URL", "http://localhost:4000/v1"),
)

raw = client.chat.completions.create(
    model=os.getenv("CHAT_MODEL", "inkling"),
    messages=[{"role": "user", "content": "Ta question"}],
)

message = raw.choices[0].message
print("Réponse :", message.content)
print("Champs disponibles :", message.model_dump())