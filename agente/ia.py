from providers.gemini import gerar_resposta

def criar_roteiro(tema):
    prompt = f"""
Escreva um roteiro para um vídeo do YouTube sobre:
{tema}

O roteiro deve ter:
- Título
- Introdução
- Desenvolvimento
- Conclusão
"""

    resposta = gerar_resposta(prompt)

    return resposta