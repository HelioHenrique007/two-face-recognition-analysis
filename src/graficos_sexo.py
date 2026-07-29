import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/pesquisa.csv")

tabela = pd.crosstab(df["Sexo"], df["Conhecimento"])

tabela.plot(kind="bar", figsize=(9,6))

plt.title("Conhecimento do Duas-Caras por sexo")

plt.xlabel("Sexo")
plt.ylabel("Número de participantes")

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

plt.savefig("figures/conhecimento_por_sexo.png", dpi=300)

plt.show()