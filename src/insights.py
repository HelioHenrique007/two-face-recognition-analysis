import pandas as pd

# Leitura dos dados
df = pd.read_csv("data/pesquisa.csv")

print("=" * 60)
print("INSIGHTS DA PESQUISA")
print("=" * 60)

# Total de participantes
print(f"\nTotal de participantes: {len(df)}")

# Percentual geral
print("\nPercentual geral de conhecimento:")

porcentagem = (
    df["Conhecimento"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

print(porcentagem)

# Curso com mais participantes
curso = df["Curso"].value_counts()

print("\nCurso com mais participantes:")
print(curso.idxmax(), "-", curso.max(), "participantes")

# Curso com menos participantes
print("\nCurso com menos participantes:")
print(curso.idxmin(), "-", curso.min(), "participante(s)")
conhece = (df["Conhecimento"] == "Conhece").sum()

print(f"\nConheciam imediatamente: {conhece}")
print(f"Percentual: {conhece/len(df)*100:.2f}%")