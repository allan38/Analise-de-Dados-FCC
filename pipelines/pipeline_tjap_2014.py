from src.extracao.extrair_pdf import extrair_texto_pdf
from src.processamento.transformar_questoes import extrair_questoes_objetivas
from src.processamento.estruturar_questoes import estruturar_questao
from src.processamento.salvar_dados import salvar_em_json
from src.processamento.classificar_tema.classificar_tema_TJAP import classificar_tema_tjap

PDF_PATH = "data/nao_processados/prova_TJAP_2014.pdf"
JSON_PATH = "data/processados/questoes_tjap_2014_categorizado.json"

texto = extrair_texto_pdf(PDF_PATH)

questoes_brutas = extrair_questoes_objetivas(texto)

questoes_estruturadas = [
    estruturar_questao(q) for q in questoes_brutas
]

for q in questoes_estruturadas:
    q["tema"] = classificar_tema_tjap(q["numero"])
    q["origem"] = "TJAP 2014"

salvar_em_json(questoes_estruturadas, JSON_PATH)

print(f"JSON TJAP 2014 gerado com sucesso com {len(questoes_estruturadas)} questões")
