import re

def extrair_questoes_objetivas(texto_completo: str) -> list[str]:

    blocos = re.split(r'\n(?=\d+\.\s)', texto_completo)
    questoes_objetivas = []

    for bloco in blocos:
        alternativas = re.findall(
            r'\n\s*\(?[A-E][\)\.\-]\s+',
            bloco
        )

        if len(alternativas) >= 5:
            questoes_objetivas.append(bloco.strip())

    return questoes_objetivas
