from joblib import load
import pandas as pd

#Carregar dados
vectorizer = load("models/tfidf_vectorizer.joblib")
X_tfidf = load("models/X_tfidf.joblib")

#Converter para DataFrame
tfidf_df = pd.DataFrame(
    X_tfidf.toarray(),
    columns=vectorizer.get_feature_names_out()
)

print("Shape da matriz TF-IDF:", tfidf_df.shape)
print("\nExemplo das primeiras linhas:")
print(tfidf_df.head())
