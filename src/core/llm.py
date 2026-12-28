import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

def get_llm():
    return init_chat_model(
        os.getenv("CHAT_MODEL", "inkling"),
        model_provider="openai",
        base_url=os.getenv("LITELLM_URL", "http://localhost:4000/v1"),
        api_key=os.getenv("LITELLM_SECRET_KEY", "sk-..."),)

llm = get_llm()