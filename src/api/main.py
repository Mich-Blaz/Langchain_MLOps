from fastapi import FastAPI
from pydantic import BaseModel
from src.core.chains import summary_chain, translation_chain
from src.agents.doc_agent import doc_agent

app = FastAPI(title="LangChain Course API", version="4.0.0")

class TextInput(BaseModel):
    text: str

class AgentInput(BaseModel):
    file_path: str
    query: str

# To complete

# To complete

@app.post("/agent")
def run_agent(input: AgentInput):
    result = doc_agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": (
                    f"Charge le document situé ici : {input.file_path}. "
                    f"Ensuite, réponds à cette question : {input.query}"
                ),
            }
        ]
    })
    return {"response": result["messages"][-1].content}