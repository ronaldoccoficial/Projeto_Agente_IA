from dotenv import load_dotenv
import os
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Erro: chave da API não encontrada.")
    exit()

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-flash-latest",
    contents="Diga apenas: Olá Ronaldo! Seu agente de IA está funcionando."
)

print(response.text)
try:
    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents="Diga apenas: Olá Ronaldo! Seu agente de IA está funcionando."
    )

    print(response.text)

except Exception as erro:
    print("Erro:")
    print(erro)