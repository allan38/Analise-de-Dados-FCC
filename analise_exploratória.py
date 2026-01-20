import json
import pandas as pd
import matplotlib.pyplot as plt

# ===============================
# 1️⃣ Carregar dados
# ===============================

JSON_PATH = "data/questoes_tjce_2022.json"

with open(JSON_PATH, "r", encoding="utf-8") as f:
    questoes = json.load(f)

df = pd.DataFrame(questoes)

print("Colunas disponíveis:")
print(df.columns)

# ===============================
# 2️⃣ Distribuição de questões por tema
# ===============================

contagem_tema = df["tema"].value_counts()

print("\nDistribuição por tema:")
print(contagem_tema)

plt.figure()
contagem_tema.plot(kind="bar")
plt.title("Distribuição de Questões por Tema")
plt.xlabel("Tema")
plt.ylabel("Quantidade de Questões")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# ===============================
# 3️⃣ Percentual por tema
# ===============================

percentual_tema = df["tema"].value_counts(normalize=True) * 100

print("\nPercentual por tema:")
print(percentual_tema.round(2))

# ===============================
# 4️⃣ Criar área macro
# ===============================

def definir_area_macro(tema: str) -> str:
    if tema in ["Língua Portuguesa", "Inglês Instrumental"]:
        return "Linguagens"
    elif tema == "Raciocínio Lógico":
        return "Raciocínio" 
    elif tema == "Ética no Serviço Público":
        return "Ética"
    elif tema.startswith("Noções de Direito"):
        return "Direito"
    else:
        return "Tecnologia da Informação"

df["area_macro"] = df["tema"].apply(definir_area_macro)

# ===============================
# 5️⃣ Distribuição por área macro
# ===============================

contagem_area = df["area_macro"].value_counts()

print("\nDistribuição por área macro:")
print(contagem_area)

plt.figure()
contagem_area.plot(kind="bar")
plt.title("Distribuição de Questões por Área Macro")
plt.xlabel("Área")
plt.ylabel("Quantidade de Questões")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# ===============================
# 6️⃣ Tamanho dos enunciados
# ===============================

df["tamanho_enunciado"] = df["enunciado"].str.len()

media_tamanho = df.groupby("tema")["tamanho_enunciado"].mean()

print("\nTamanho médio do enunciado por tema:")
print(media_tamanho.round(1))

plt.figure()
media_tamanho.sort_values().plot(kind="barh")
plt.title("Tamanho Médio do Enunciado por Tema")
plt.xlabel("Número de Caracteres")
plt.ylabel("Tema")
plt.tight_layout()
plt.show()

# ===============================
# 7️⃣ Boxplot — distribuição dos tamanhos
# ===============================

plt.figure()
df.boxplot(column="tamanho_enunciado", by="area_macro", grid=False)
plt.title("Distribuição do Tamanho dos Enunciados por Área")
plt.suptitle("")
plt.xlabel("Área")
plt.ylabel("Número de Caracteres")
plt.tight_layout()
plt.show()

print("Colunas disponíveis:")
print(df.columns)

df.to_csv("data/questoes_tjce_2022_final.csv", index=False)
