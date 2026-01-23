import json
import pandas as pd
import matplotlib.pyplot as plt

#Carregar dados
JSON_PATH = "data/processados/dataset_fcc_categorizado.json"

with open(JSON_PATH, "r", encoding="utf-8") as f:
    questoes = json.load(f)

df = pd.DataFrame(questoes)

print("Colunas disponíveis:")
print(df.columns)

#Distribuição de questões por tema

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

#Percentual por tema
percentual_tema = df["tema"].value_counts(normalize=True) * 100

print("\nPercentual por tema:")
print(percentual_tema.round(2))
