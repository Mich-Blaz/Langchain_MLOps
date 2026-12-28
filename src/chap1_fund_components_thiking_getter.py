from langchain_core.messages import HumanMessage, SystemMessage
from src.core.llm import llm,llm_litellm
from src.core.tools import word_count, char_count

print("\n=== Chapitre 1 : Composants fondamentaux ===\n")

print("--- INVOKE ---")
response = llm.invoke([
    SystemMessage(content="TU PARLES SEULEMENT FRANCAIS : Tu es un assistant expert en MLOps."),
    HumanMessage(content="Explique en quoi LangChain aide à structurer une application LLM.")
])

print(response)


print("--- INVOKELITELLM ---")
response = llm_litellm.invoke([
    SystemMessage(content="TU PARLES SEULEMENT FRANCAIS Tu es un assistant expert en MLOps."),
    HumanMessage(content="Explique en quoi LangChain aide à structurer une application LLM.")
])

print(response)