import pandas as pd
from scipy.stats import chi2_contingency

# Lê os dados
df = pd.read_csv("data/pesquisa.csv")

# Tabela de contingência
tabela = pd.crosstab(df["Sexo"], df["Conhecimento"])

print("Tabela de contingência:")
print(tabela)

# Teste do qui-quadrado
qui2, p, gl, esperado = chi2_contingency(tabela)

print("\nResultado do teste")
print(f"Qui-quadrado = {qui2:.3f}")
print(f"Graus de liberdade = {gl}")
print(f"Valor-p = {p:.5f}")

print("\nFrequências esperadas:")
print(pd.DataFrame(
    esperado,
    index=tabela.index,
    columns=tabela.columns
))