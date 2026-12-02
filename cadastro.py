# Função para salvar o jogador
def salvar_jogador(nome, pontuacao):
    # Salva no formato: nome,pontuacao
    with open("jogadores.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{nome},{pontuacao}\n")
    print(f"✅ Jogador {nome} cadastrado com sucesso!\n")

# Função para listar usando SPLIT
def listar_jogadores():
    print("\n--- Lista de Jogadores ---")
    with open("jogadores.txt", "r", encoding="utf-8") as arquivo:
        linhas = arquivo.readlines()

    if not linhas:
        print("Nenhum jogador cadastrado ainda.")
    else:
        for linha in linhas:
            # AQUI ESTÁ O SPLIT NO CADASTRO
            # Quebra "Paola Dutra,100" em ["Paola Dutra", "100"]
            nome, pontuacao = linha.strip().split(",")
            print(f"Jogador: {nome} - Pontos: {pontuacao}")

# Menu principal
def menu():
    while True:
        print("\n=== CADASTRO DE JOGADORES ===")
        print("1 - Cadastrar Novo Jogador")
        print("2 - Ver Jogadores Cadastrados")
        print("3 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Digite o nome do jogador: ")
            pontuacao = input("Digite a pontuação inicial: ")
            salvar_jogador(nome, pontuacao)

        elif opcao == "2":
            listar_jogadores()

        elif opcao == "3":
            print("Saindo do programa. Até logo!")
            break
        else:
            print("❌ Opção inválida! Tente novamente.\n")

if __name__ == "__main__":
    menu()