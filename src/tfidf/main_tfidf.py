import json
import pandas as pd
from pathlib import Path
from joblib import dump

from tfidf_features import gerar_tfidf  # 👈 reutilização correta

DATA_PATH = Path("data/processados/dataset_fcc_categorizado.json")
MODELS_PATH = Path("models")
MODELS_PATH.mkdir(exist_ok=True)

# 1️⃣ Carregar dataset único
with open(DATA_PATH, "r", encoding="utf-8") as f:
    dados = json.load(f)

df = pd.DataFrame(dados)

# 2️⃣ Gerar TF-IDF
X_tfidf, vectorizer = gerar_tfidf(df, "enunciado")

# 3️⃣ Salvar artefatos
dump(vectorizer, MODELS_PATH / "tfidf_vectorizer.joblib")
dump(X_tfidf, MODELS_PATH / "X_tfidf.joblib")
dump(df["tema"].values, MODELS_PATH / "y_temas.joblib")

print("TF-IDF gerado com sucesso a partir do dataset unificado")
