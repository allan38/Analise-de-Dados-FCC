import json
import pandas as pd
from joblib import load
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from pathlib import Path

# ==============================
# Configurações de caminho
# ==============================
DATA_PATH = Path("data/processados/dataset_fcc_categorizado.json")
MODELS_PATH = Path("models")
OUTPUTS_PATH = Path("outputs")

OUTPUTS_PATH.mkdir(exist_ok=True)

# ==============================
# 1️⃣ Carregar dados
# ==============================
with open(DATA_PATH, "r", encoding="utf-8") as f:
    questoes = json.load(f)

df = pd.DataFrame(questoes)

print("Total de questões:", len(df))
print("Temas:", df["tema"].unique())

# ==============================
# 2️⃣ Carregar TF-IDF
# ==============================
X_tfidf = load(MODELS_PATH / "X_tfidf.joblib")

# ==============================
# 3️⃣ Definir número de clusters
# ==============================
n_clusters = df["tema"].nunique()
print("Número de clusters:", n_clusters)

# ==============================
# 4️⃣ Treinar KMeans
# ==============================
kmeans = KMeans(
    n_clusters=n_clusters,
    random_state=42,
    n_init=10
)

clusters = kmeans.fit_predict(X_tfidf)

# ==============================
# 5️⃣ Avaliação
# ==============================
sil_score = silhouette_score(X_tfidf, clusters)
print(f"Silhouette Score: {sil_score:.3f}")

# ==============================
# 6️⃣ Anexar clusters ao DataFrame
# ==============================
df["cluster"] = clusters

# ==============================
# 7️⃣ Cruzamento Tema x Cluster
# ==============================
tabela = pd.crosstab(df["tema"], df["cluster"])

print("\nTema x Cluster:")
print(tabela)

tabela.to_csv(OUTPUTS_PATH / "tabela_tema_cluster.csv", encoding="utf-8")

# ==============================
# 8️⃣ Análise qualitativa dos clusters
# ==============================
print("\nExemplo de questões por cluster:\n")

for cluster_id in sorted(df["cluster"].unique()):
    print("=" * 60)
    print(f"CLUSTER {cluster_id}")
    print("=" * 60)

    exemplo = df[df["cluster"] == cluster_id][["tema", "enunciado"]].head(3)
    print(exemplo)

    # Salvar todas as questões do cluster
    df[df["cluster"] == cluster_id][["tema", "enunciado"]].to_csv(
        OUTPUTS_PATH / f"cluster_{cluster_id}_questoes.csv",
        index=False,
        encoding="utf-8"
    )

print("\nAnálise dos clusters concluída.")
