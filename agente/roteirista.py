from providers.gemini import gerar_resposta


class Roteirista:

    def criar_roteiro(self, tema):

        with open("prompts/roteiro.txt", "r", encoding="utf-8") as arquivo:
            prompt = arquivo.read()

        prompt = prompt.replace("{tema}", tema)

        return gerar_resposta(prompt)