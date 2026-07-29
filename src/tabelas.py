import pandas as pd

df = pd.read_csv("data/pesquisa.csv")

print("="*60)
print("TABELA CRUZADA")
print("="*60)

tabela = pd.crosstab(df["Sexo"], df["Conhecimento"])

print(tabela)
print("\n")

porcentagem = pd.crosstab(
    df["Sexo"],
    df["Conhecimento"],
    normalize="index"
) * 100

print(round(porcentagem,2))