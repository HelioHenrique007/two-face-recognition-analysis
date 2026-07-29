import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/pesquisa.csv")

tabela = pd.crosstab(df["Curso"], df["Conhecimento"])

tabela.plot(
    kind="bar",
    figsize=(12,6)
)

plt.title("Conhecimento do Duas-Caras por curso")

plt.xlabel("Curso")
plt.ylabel("Número de participantes")

plt.xticks(rotation=45)

plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()

plt.savefig("figures/conhecimento_por_curso.png", dpi=300)

plt.show()