print("=== ESTOQUE DA LOJA ===")

try:
    arquivo = open("roupas.txt", "r", encoding="utf-8")
    linhas = arquivo.readlines()
    arquivo.close()
except FileNotFoundError:
    print("Nenhuma roupa cadastrada ainda.")
    exit()

if not linhas:
    print("Nenhuma roupa cadastrada ainda.")
else:
    for linha in linhas:
        # SPLIT quebra "Camiseta Preta,M,59.90,10"
        nome, tamanho, preco, quantidade = linha.strip().split(",")
        print(f"Roupa: {nome} | Tam: {tamanho} | Preço: R$ {preco} | Qtd: {quantidade}")