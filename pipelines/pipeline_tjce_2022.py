from src.extracao.extrair_pdf import extrair_texto_pdf
from src.processamento.transformar_questoes import extrair_questoes_objetivas
from src.processamento.estruturar_questoes import estruturar_questao
from src.processamento.salvar_dados import salvar_em_json
from src.processamento.classificar_tema.classificar_tema_TJCE import classificar_tema_por_numero

PDF_PATH = "data/nao_processados/prova_TJCE_2022.pdf"
JSON_PATH = "data/processados/questoes_tjce_2022_categorizado.json"

texto = extrair_texto_pdf(PDF_PATH)

questoes_brutas = extrair_questoes_objetivas(texto)

questoes_estruturadas = [
    estruturar_questao(q) for q in questoes_brutas
]

for q in questoes_estruturadas:
    q["tema"] = classificar_tema_por_numero(q["numero"]),
    q["origem"] = "TJCE 2022"

salvar_em_json(questoes_estruturadas, JSON_PATH)

print(f"JSON gerado com sucesso com {len(questoes_estruturadas)} questões")

