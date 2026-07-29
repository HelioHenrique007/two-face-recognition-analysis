import pandas as pd

dados = []

# -------- HOMENS --------

# Física (16 conhecem)
for _ in range(16):
    dados.append(["Masculino", "Física", "Conhece"])

# Agronomia (4 não conhecem)
for _ in range(4):
    dados.append(["Masculino", "Agronomia", "Não conhece"])

# Estatística (4 conhecem)
for _ in range(4):
    dados.append(["Masculino", "Estatística", "Conhece"])

# Sociologia (5 conhecem)
for _ in range(5):
    dados.append(["Masculino", "Sociologia", "Conhece"])

# Sociologia (3 não conhecem)
for _ in range(3):
    dados.append(["Masculino", "Sociologia", "Não conhece"])

# Letras (3 conhecem)
for _ in range(3):
    dados.append(["Masculino", "Letras", "Conhece"])

# Letras (2 não conhecem)
for _ in range(2):
    dados.append(["Masculino", "Letras", "Não conhece"])

# Química (6 conhecem)
for _ in range(6):
    dados.append(["Masculino", "Química", "Conhece"])

# Comunicação (3 conhecem)
for _ in range(3):
    dados.append(["Masculino", "Comunicação", "Conhece"])

# Comunicação (1 não conhece)
for _ in range(1):
    dados.append(["Masculino", "Comunicação", "Não conhece"])

# Engenharia (5 conhecem)
for _ in range(5):
    dados.append(["Masculino", "Engenharia", "Conhece"])

# Computação (4 conhecem)
for _ in range(4):
    dados.append(["Masculino", "Computação", "Conhece"])

# -------- MULHERES --------

# Física
for _ in range(8):
    dados.append(["Feminino", "Física", "Conhece"])

for _ in range(4):
    dados.append(["Feminino", "Física", "Conhece por foto"])

for _ in range(2):
    dados.append(["Feminino", "Física", "Não conhece"])

# Química
for _ in range(6):
    dados.append(["Feminino", "Química", "Conhece"])

# História
for _ in range(4):
    dados.append(["Feminino", "História", "Conhece"])

# Letras
for _ in range(4):
    dados.append(["Feminino", "Letras", "Não conhece"])

# Comunicação
for _ in range(2):
    dados.append(["Feminino", "Comunicação", "Não conhece"])

# Serviço Social
for _ in range(5):
    dados.append(["Feminino", "Serviço Social", "Conhece"])

# Farmácia
for _ in range(5):
    dados.append(["Feminino", "Farmácia", "Conhece por foto"])

# Agronomia
for _ in range(3):
    dados.append(["Feminino", "Agronomia", "Não conhece"])

# Computação
for _ in range(2):
    dados.append(["Feminino", "Computação", "Conhece"])

# Artes Visuais
for _ in range(3):
    dados.append(["Feminino", "Artes Visuais", "Não conhece"])

# Geologia
for _ in range(1):
    dados.append(["Feminino", "Geologia", "Conhece"])

# Sociologia
for _ in range(4):
    dados.append(["Feminino", "Sociologia", "Conhece por foto"])

for _ in range(3):
    dados.append(["Feminino", "Sociologia", "Não conhece"])

# Criando DataFrame
df = pd.DataFrame(
    dados,
    columns=["Sexo", "Curso", "Conhecimento"]
)

# Salvando CSV
df.to_csv("data/pesquisa.csv", index=False, encoding="utf-8-sig")

print(f"Arquivo criado com {len(df)} participantes!")
