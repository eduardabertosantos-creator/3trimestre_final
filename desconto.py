nome_busca = input("Qual roupa vai ter desconto? ")
desconto = float(input("Desconto em % (ex: 10): "))

try:
    arquivo = open("roupas.txt", "r", encoding="utf-8")
    linhas = arquivo.readlines()
    arquivo.close()
except FileNotFoundError:
    print("Estoque vazio.")
    exit()

achou = False
novas_linhas = []

for linha in linhas:
    linha = linha.strip()
    if linha == "":
        continue
    nome, tamanho, preco, quantidade = linha.split(",")
    preco = float(preco)

    if nome.lower() == nome_busca.lower():
        achou = True
        novo_preco = preco - (preco * desconto / 100)
        print(f"✅ {nome}: de R$ {preco:.2f} por R$ {novo_preco:.2f}")
        preco = novo_preco

    novas_linhas.append(f"{nome},{tamanho},{preco},{quantidade}\n")

arquivo = open("roupas.txt", "w", encoding="utf-8")
arquivo.writelines(novas_linhas)
arquivo.close()

if not achou:
    print("❌ Roupa não encontrada!")