# 1. Tenta abrir o arquivo
try:
    arquivo = open("jogadores.txt", "r", encoding="utf-8")
    linhas = arquivo.readlines()
    arquivo.close()
except FileNotFoundError:
    print("Nenhum jogador cadastrado ainda. Rode o cadastro primeiro!")
    exit()

# 2. Inicializa as variáveis para a busca
maior_pontuacao = 0
melhor_jogador = ""

# 3. Percorre cada linha do arquivo
for linha in linhas:
    # Quebra "Paola Dutra,100" em nome e pontos usando SPLIT
    nome, pts = linha.strip().split(",")
    pts = int(pts)

    # Compara as pontuações
    if pts > maior_pontuacao:
        maior_pontuacao = pts
        melhor_jogador = nome

# 4. Exibe o resultado final
print(f"Melhor jogador: {melhor_jogador} com {maior_pontuacao} pontos")