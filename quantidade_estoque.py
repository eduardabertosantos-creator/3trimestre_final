try:
    arquivo = open("roupas.txt", "r", encoding="utf-8")
    linhas = arquivo.readlines()
    arquivo.close()
except FileNotFoundError:
    print("Estoque vazio.")
    exit()

total = 0
print("=== QUANTIDADE NO ESTOQUE ===")

for linha in linhas:
    linha = linha.strip()
    if linha == "":
        continue

    partes = linha.split(",")

    # Se a linha não tem exatamente 4 partes, mostra o erro e pula
    if len(partes) != 4:
        print(f"⚠️ Linha com erro, pulando: {linha}")
        print(f"   Ela tem {len(partes)} partes, era pra ter 4!")
        continue

    nome, tamanho, preco, quantidade = partes
    quantidade = int(quantidade)
    total = total + quantidade
    print(f"{nome} ({tamanho}): {quantidade} peças")

print(f"\nTOTAL DE ROUPAS: {total} peças")