import re

def estruturar_questao(texto_questao: str) -> dict:

    # Número da questão
    numero_questao = re.search(r'(\d+)\.\s', texto_questao)
    numero = int(numero_questao.group(1)) if numero_questao else None

    # Remove número do início
    texto_sem_numero = re.sub(r'^\d+\.\s*', '', texto_questao)

    # Divide enunciado e alternativas
    partes = re.split(r'\n\s*\(?[A-E][\)\.\-]\s+', texto_sem_numero)

    enunciado = partes[0].strip()
    textos_alternativas = partes[1:]

    letras = ["A", "B", "C", "D", "E"]
    alternativas = {
        letra: texto.strip()
        for letra, texto in zip(letras, textos_alternativas)
    }

    return {
        "numero": numero,
        "enunciado": enunciado,
        "alternativas": alternativas
    }
