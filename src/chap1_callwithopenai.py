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


response = client.responses.create(
    model=os.getenv("CHAT_MODEL", "inkling"),
    input="Intelligence artificielle Partie de Informatique, nouvelles technologies, raisonnement Pratiqué par Chercheur ou chercheuse en intelligence artificielle (d), ingénieur en intelligence artificielle Champs Intelligence artificielle symbolique connexionnisme ethical artificial intelligence (d) apprentissage automatique Histoire Histoire de l'intelligence artificielle Intelligence artificielle L'intelligence artificielle (IA) est l'ensemble des programmes ou algorithmes permettant aux machines d'effectuer des tâches typiquement associées à l'intelligence humaine, comme l'apprentissage, le raisonnement, la résolution de problème, la perception ou la prise de décision. L'intelligence artificielle est également le champ de recherche visant à développer de telles machines ainsi que les systèmes"
)

print(response.output_text)
print("Entrée :", response.usage.input_tokens)
print("Sortie :", response.usage.output_tokens)
print("Total :", response.usage.total_tokens)