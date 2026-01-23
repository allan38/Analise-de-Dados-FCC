import json

ARQUIVOS = [
    "data/processados/questoes_tjce_2022_categorizado.json",
    "data/processados/questoes_tjap_2014_categorizado.json"
]

dataset = []

for path in ARQUIVOS:
    with open(path, "r", encoding="utf-8") as f:
        dataset.extend(json.load(f))

with open("data/processados/dataset_fcc_categorizado.json", "w", encoding="utf-8") as f:
    json.dump(dataset, f, ensure_ascii=False, indent=2)

print(f"Dataset unificado gerado com {len(dataset)} questões")
