import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from src.core.llm import llm_litellm

load_dotenv()

checkpointer = InMemorySaver()

agent = create_agent(
    model=llm_litellm,
    tools=[],
    system_prompt="Tu es un assistant utile et précis.",
    checkpointer=checkpointer,
)
alice_config = {"configurable": {"thread_id": "alice"}}
bob_config = {"configurable": {"thread_id": "bob"}}
charlie_config = {"configurable": {"thread_id": "charlie"}}

# Alice talks
response = agent.invoke(
    {"messages": [{"role": "user", "content": "Bonjour, je m'appelle Alice."}]},
    config=alice_config,
)
print('=============================================')
print(response["messages"][-1].content)


# Bob talks
response = agent.invoke(
    {"messages": [{"role": "user", "content": "Bonjour, je m'appelle Bob mais tu peux m'appler Boby the fish."}]},
    config=bob_config,
)
print('=============================================')
print(response["messages"][-1].content)

# Alice talks again
response = agent.invoke(
    {"messages": [{"role": "user", "content": "Je fais médecine depuis ientôt plus de 4 ans"}]},
    config=alice_config,
)
print('=============================================')
print(response["messages"][-1].content)

# Charlie talks
response = agent.invoke(
    {"messages": [{"role": "user", "content": "Bonjour Moi c'est Charlie et j'adore le chocolat!! Mais en même temps je suis chocolatier"}]},
    config=charlie_config,
)
print('=============================================')
print(response["messages"][-1].content)

# Bob talks again
response = agent.invoke(
    {"messages": [{"role": "user", "content": "En tant que retraité, j'ai bien aimé ma carrière de pompier"}]},
    config=bob_config,
)
print('=============================================')
print(response["messages"][-1].content)

# Final question for Alice
response = agent.invoke(
    {"messages": [{"role": "user", "content": "Je fais quelle étude et à quelle niveau ?"}]},
    config=alice_config,
)
print('=============================================')
print(response["messages"][-1].content)

# Final question for Bob
response = agent.invoke(
    {"messages": [{"role": "user", "content": "Tu penses que j'ai quel age ?"}]},
    config=bob_config,
)
print('=============================================')
print(response["messages"][-1].content)

# Final question for Charlie
response = agent.invoke(
    {"messages": [{"role": "user", "content": "Tu penses que c'est quoi ma passion ?"}]},
    config=charlie_config,
)
print('=============================================')
print(response["messages"][-1].content)