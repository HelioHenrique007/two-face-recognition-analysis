import pandas as pd

# Lê o banco de dados
df = pd.read_csv("data/pesquisa.csv")

# Quantidade de participantes por curso
print("Participantes por curso:\n")
print(df["Curso"].value_counts())

# Quantidade de pessoas que conhecem por curso
print("\nConhecimento por curso:\n")
print(pd.crosstab(df["Curso"], df["Conhecimento"]))