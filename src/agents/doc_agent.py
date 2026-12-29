import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from src.documents.tools import read_pdf_excerpt_tool
from src.core.llm import llm_litellm

load_dotenv()

checkpointer = InMemorySaver()

TOOLS = [read_pdf_excerpt_tool]

doc_agent  = create_agent(
    model=llm_litellm,
    tools=TOOLS,
    system_prompt=(
        "Tu es un assistant spécialisé dans l'analyse de documents. "
        "Tu utilises uniquement les tools fournis. "
        "Tu n'inventes jamais un résultat absent du document."
    ),
)

result = doc_agent.invoke({
    "messages": [
        {"role": "user", "content": "Charge le PDF data/pdf/1.pdf puis explique son sujet principal."}
    ]
})

print(result["messages"][-1].content)
print(result)