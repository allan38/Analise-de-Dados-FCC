import json
from typing import Any

def salvar_em_json(dados: Any, caminho: str) -> None:

    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(
            dados,
            f,
            ensure_ascii=False, 
            indent=2             
        )
