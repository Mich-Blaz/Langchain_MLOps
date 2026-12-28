import os 
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_litellm import ChatLiteLLM
load_dotenv()

def get_llm():
    return init_chat_model(
        os.getenv("CHAT_MODEL", "inkling"),
        model_provider = 'openai',
        base_url=os.getenv("LITELLM_URL", "http://localhost:4000/v1"),
        api_key=os.getenv("LITELLM_SECRET_KEY", "sk-..."),)

llm = get_llm()

def get_llm_litellm():
    return ChatLiteLLM(
    model=os.getenv("CHAT_MODEL", "inkling"),
    api_base=os.getenv("LITELLM_URL", "http://192.168.1.16:4000"),
    api_key=os.environ["LITELLM_SECRET_KEY"],
)

llm_litellm = get_llm_litellm()