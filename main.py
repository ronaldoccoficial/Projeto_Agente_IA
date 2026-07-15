from agente.roteirista import criar_roteiro

print("========== AGENTE IA ==========")
print("1 - Criar roteiro")
print("2 - Sair")

opcao = input("Escolha uma opção: ")

if opcao == "1":
    tema = input("Digite o tema do vídeo: ")

    roteiro = criar_roteiro(tema)

    with open(f"roteiros/{tema}.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write(roteiro)

    print("✅ Roteiro criado com sucesso!")

elif opcao == "2":
    print("Até a próxima!")

else:
    print("❌ Opção inválida.")