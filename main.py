import json
import pandas as pd
from tfidf_features import gerar_tfidf

#pipeline de estruturação das questões e categorização

# from extrair_pdf import extrair_texto_pdf
# from transformar_questoes import extrair_questoes_objetivas
# from estruturar_questoes import estruturar_questao
# from salvar_dados import salvar_em_json
# from classificar_tema import classificar_tema_por_numero
#
# PDF_PATH = "data/prova_TJCE_2022.pdf"
# JSON_PATH = "data/questoes_tjce_2022_FINAL.json"
#
# texto = extrair_texto_pdf(PDF_PATH)
# questoes_brutas = extrair_questoes_objetivas(texto)
#
# questoes_estruturadas = [
#     estruturar_questao(q) for q in questoes_brutas
# ]
#
# for q in questoes_estruturadas:
#     q["tema"] = classificar_tema_por_numero(q["numero"])
#
# salvar_em_json(questoes_estruturadas, JSON_PATH)
#
# print(f"JSON gerado com sucesso com {len(questoes_estruturadas)} questões")

# processo de TF-IDF

JSON_PATH = "data/questoes_tjce_2022_categorizado.json"

with open(JSON_PATH, "r", encoding="utf-8") as f:
    questoes = json.load(f)

df = pd.DataFrame(questoes)

print("Colunas disponíveis:", df.columns.tolist())
print("Total de questões:", len(df))

X_tfidf, vectorizer = gerar_tfidf(
    df=df,
    coluna_texto="enunciado"
)

print("TF-IDF gerado com sucesso!")
print("Shape da matriz:", X_tfidf.shape)
