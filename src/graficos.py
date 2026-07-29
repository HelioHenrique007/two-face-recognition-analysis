import pandas as pd
import matplotlib.pyplot as plt

# Lendo os dados
df = pd.read_csv("data/pesquisa.csv")

# Contagem
contagem = df["Conhecimento"].value_counts()

# Figura
plt.figure(figsize=(9,6))

contagem.plot(
    kind="bar",
    color=["royalblue", "orange", "crimson"]
)

plt.title(
    "Reconhecimento do vilão Duas-Caras",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Categoria", fontsize=12)
plt.ylabel("Número de participantes", fontsize=12)

plt.grid(axis="y", linestyle="--", alpha=0.5)

# Escreve o valor em cima de cada barra
for i, valor in enumerate(contagem):
    plt.text(i, valor + 0.5, str(valor),
             ha="center",
             fontsize=11)

plt.tight_layout()

# Salva automaticamente
plt.savefig("figures/conhecimento_geral.png", dpi=300)

plt.show()