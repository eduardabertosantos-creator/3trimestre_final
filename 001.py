# exercício 1: a partir do conjunto de dados fornecido de as cinco primeiras linhas e as cinco ultimas linhas

import pandas as pd

# Carrega o conjunto de dados CSV
df = pd.read_csv("carros.csv")

# Exibe as 5 primeiras linhas
print("--- PRIMEIRAS 5 LINHAS ---")
print(df.head())

# Exibe as 5 últimas linhas
print("\n--- ÚLTIMAS 5 LINHAS ---")
print(df.tail())