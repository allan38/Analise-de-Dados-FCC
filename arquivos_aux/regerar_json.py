import json
from classificar_tema import classificar_tema_por_numero

JSON_ENTRADA = "data/questoes_tjce_2022.json"
JSON_SAIDA = "data/questoes_tjce_2022_categorizado.json"

with open(JSON_ENTRADA, "r", encoding="utf-8") as f:
    questoes = json.load(f)

for questao in questoes:
    numero = questao.get("numero")
    questao["tema"] = classificar_tema_por_numero(numero)

with open(JSON_SAIDA, "w", encoding="utf-8") as f:
    json.dump(questoes, f, ensure_ascii=False, indent=2)

print(f"JSON categorizado gerado com sucesso: {JSON_SAIDA}")
print(f"Total de questões: {len(questoes)}")
