import json
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report, accuracy_score
from nltk.corpus import stopwords
from joblib import dump

# ===============================
# 1️⃣ Carregar dados rotulados
# ===============================
JSON_PATH = "data/processados/dataset_fcc_categorizado.json"

with open(JSON_PATH, "r", encoding="utf-8") as f:
    questoes = json.load(f)

df = pd.DataFrame(questoes)

print("Total de questões:", len(df))
print("Temas disponíveis:", df["tema"].unique())

# ===============================
# 2️⃣ Separar texto e rótulo
# ===============================
X = df["enunciado"]
y = df["tema"]

# ===============================
# 3️⃣ Split treino / teste
# ===============================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y  # mantém proporção dos temas
)

# ===============================
# 4️⃣ TF-IDF (para Naive Bayes)
# ===============================
stopwords_pt = stopwords.words("portuguese")

vectorizer = TfidfVectorizer(
    max_features=1000,
    min_df=2,
    stop_words=stopwords_pt
)

X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

print("Shape TF-IDF treino:", X_train_tfidf.shape)
print("Shape TF-IDF teste:", X_test_tfidf.shape)

# ===============================
# 5️⃣ Treinar Naive Bayes
# ===============================
nb_model = MultinomialNB()
nb_model.fit(X_train_tfidf, y_train)

# ===============================
# 6️⃣ Avaliação
# ===============================
y_pred = nb_model.predict(X_test_tfidf)

print("\nAccuracy:", accuracy_score(y_test, y_pred))
print("\nRelatório de Classificação:\n")
print(classification_report(y_test, y_pred))

# ===============================
# 7️⃣ Salvar modelo e vetorizador
# ===============================
dump(nb_model, "models/nb_model.joblib")
dump(vectorizer, "models/tfidf_nb_vectorizer.joblib")

print("\nModelo Naive Bayes salvo com sucesso.")
