nome_busca = input("Digite o nome da roupa para vender: ")
qtd_vender = int(input("Quantas quer vender? "))

try:
    arquivo = open("roupas.txt", "r", encoding="utf-8")
    linhas = arquivo.readlines()
    arquivo.close()
except FileNotFoundError:
    print("Nenhuma roupa cadastrada ainda.")
    exit()

achou = False
novas_linhas = []

for linha in linhas:
    # SPLIT para separar os dados
    nome, tamanho, preco, quantidade = linha.strip().split(",")
    quantidade = int(quantidade)

    if nome.lower() == nome_busca.lower():
        achou = True
        if quantidade >= qtd_vender:
            quantidade = quantidade - qtd_vender
            total = qtd_vender * float(preco)
            print(f"✅ Venda feita! Total: R$ {total:.2f}")
            print(f"Restam {quantidade} no estoque.")
        else:
            print(f"❌ Estoque insuficiente! Só tem {quantidade}.")

    novas_linhas.append(f"{nome},{tamanho},{preco},{quantidade}\n")

# Reescreve o arquivo com o estoque atualizado
arquivo = open("roupas.txt", "w", encoding="utf-8")
arquivo.writelines(novas_linhas)
arquivo.close()

if not achou:
    print("❌ Roupa não encontrada!")