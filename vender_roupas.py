try:
    arquivo = open("roupas.txt", "r", encoding="utf-8")
    linhas = arquivo.readlines()
    arquivo.close()
except FileNotFoundError:
    print("Nenhuma roupa cadastrada ainda.")
    exit()

maior_preco = 0
roupa_cara = ""

for linha in linhas:
    # SPLIT para pegar o preço
    nome, tamanho, preco, quantidade = linha.strip().split(",")
    preco = float(preco)

    if preco > maior_preco:
        maior_preco = preco
        roupa_cara = nome

print(f"Roupa mais cara: {roupa_cara} - R$ {maior_preco:.2f}")