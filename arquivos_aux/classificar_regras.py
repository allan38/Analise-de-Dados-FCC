from temas_edital import TEMAS

def classificar_por_regras(texto: str) -> str:
    texto = texto.lower()
    pontuacao = {}

    for tema, palavras in TEMAS.items():
        pontuacao[tema] = sum(
            1 for palavra in palavras if palavra in texto
        )

    tema_final = max(pontuacao, key=pontuacao.get)

    return tema_final if pontuacao[tema_final] > 0 else "Indefinido"
