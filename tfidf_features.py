from sklearn.feature_extraction.text import TfidfVectorizer
from nltk.corpus import stopwords

stopwords_pt = stopwords.words("portuguese")

def gerar_tfidf(df, coluna_texto):
    vectorizer = TfidfVectorizer(
        lowercase=True,
        stop_words=stopwords_pt,
        max_df=0.9,
        min_df=2,
        ngram_range=(1, 2)
    )

    X = vectorizer.fit_transform(df[coluna_texto])

    return X, vectorizer
