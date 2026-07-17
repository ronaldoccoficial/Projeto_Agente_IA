from agente.roteirista import Roteirista
import os

tema = input("Digite um tema: ")

roteirista = Roteirista()

roteiro = roteirista.criar_roteiro(tema)

os.makedirs("roteiros", exist_ok=True)

nome = tema.lower().replace(" ", "_") + ".txt"

caminho = os.path.join("roteiros", nome)

with open(caminho, "w", encoding="utf-8") as arquivo:
    arquivo.write(roteiro)

print()

print("✅ Roteiro criado!")

print(f"📂 Salvo em {caminho}")