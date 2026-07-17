from dotenv import load_dotenv
import os
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def gerar_resposta(prompt):
    resposta = client.models.generate_content(
        model="gemini-flash-latest",
        contents=prompt
    )

    return resposta.text