import pandas as pd
import matplotlib.pyplot as plt

# Lê os dados
df = pd.read_csv("data/pesquisa.csv")

# -------------------------
# Gráfico 1
# Conhecimento geral
# -------------------------

contagem = df["Conhecimento"].value_counts()

plt.figure(figsize=(8,5))
contagem.plot(
    kind="bar",
    color=["royalblue","orange","crimson"]
)

plt.title("Conhecimento do personagem Duas-Caras")
plt.xlabel("Categoria")
plt.ylabel("Número de participantes")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()

plt.savefig("figures/grafico_geral.png", dpi=300)
plt.close()

# -------------------------
# Gráfico 2
# Sexo x Conhecimento
# -------------------------

tabela = pd.crosstab(df["Sexo"], df["Conhecimento"])

plt.figure(figsize=(8,5))
tabela.plot(kind="bar")

plt.title("Conhecimento por sexo")
plt.xlabel("Sexo")
plt.ylabel("Número de participantes")

plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()

plt.savefig("figures/grafico_sexo.png", dpi=300)
plt.close()

# -------------------------
# Gráfico 3
# Cursos
# -------------------------

curso = df["Curso"].value_counts()

plt.figure(figsize=(10,6))

curso.plot(kind="bar")

plt.title("Participantes por curso")

plt.xlabel("Curso")
plt.ylabel("Quantidade")

plt.xticks(rotation=45)

plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()

plt.savefig("figures/grafico_cursos.png", dpi=300)
plt.close()

print("Todos os gráficos foram gerados!")