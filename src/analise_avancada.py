import pandas as pd

# Lê os dados
df = pd.read_csv("data/pesquisa.csv")

print("="*60)
print("ANÁLISE AVANÇADA")
print("="*60)

# Tabela cruzada
tabela = pd.crosstab(df["Curso"], df["Conhecimento"])

print("\nTabela de contingência:\n")
print(tabela)

print("\n" + "="*60)

# Porcentagens por curso
porcentagem = pd.crosstab(
    df["Curso"],
    df["Conhecimento"],
    normalize="index"
).round(3) * 100

print("PORCENTAGEM POR CURSO\n")
print(porcentagem)