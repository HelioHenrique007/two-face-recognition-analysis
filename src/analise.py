import pandas as pd

# Lê o banco de dados
df = pd.read_csv("data/pesquisa.csv")

print("=" * 50)
print("ANÁLISE DA PESQUISA")
print("=" * 50)

print("\nQuantidade de participantes:")
print(len(df))

print("\nPrimeiras linhas:")
print(df.head())

print("\nColunas:")
print(df.columns)

print("\nResumo do DataFrame:")
print(df.info())
print("\nQuantidade por sexo:")
print(df["Sexo"].value_counts())
print("\nConhecimento do personagem:")
print(df["Conhecimento"].value_counts())
print("\nQuantidade por sexo:")
print(df["Sexo"].value_counts())

print("\nConhecimento do personagem:")
print(df["Conhecimento"].value_counts())

print("\nQuantidade por curso:")
print(df["Curso"].value_counts())
print("\nPorcentagem de conhecimento:")
print(round(df["Conhecimento"].value_counts(normalize=True) * 100, 2))
print("\nConhecimento por sexo:")
print(pd.crosstab(df["Sexo"], df["Conhecimento"]))