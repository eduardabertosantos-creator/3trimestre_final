# Função para salvar a roupa no arquivo TXT
def salvar_roupa(nome, tamanho, preco, quantidade):
    # Salva no formato: nome,tamanho,preco,quantidade
    with open("roupas.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{nome},{tamanho},{preco},{quantidade}\n")
    print(f"✅ {nome} cadastrada com sucesso!\n")

# Menu de cadastro
def menu():
    while True:
        print("=== CADASTRO DE ROUPAS ===")
        print("1 - Cadastrar Roupa")
        print("2 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome da roupa: ")
            tamanho = input("Tamanho (P/M/G): ")
            preco = input("Preço: ")
            quantidade = input("Quantidade: ")
            salvar_roupa(nome, tamanho, preco, quantidade)
        elif opcao == "2":
            print("Saindo...")
            break
        else:
            print("❌ Opção inválida!")

if __name__ == "__main__":
    menu()