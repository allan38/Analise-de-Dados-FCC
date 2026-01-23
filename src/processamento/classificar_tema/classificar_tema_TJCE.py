def classificar_tema_por_numero(numero) -> str:
    if 1 <= numero <= 10:
        return "Língua Portuguesa"
    elif 11 <= numero <= 13:
        return "Inglês Instrumental"
    elif 14 <= numero <= 17:
        return "Raciocínio Lógico"
    elif 18 <= numero <= 20:
        return "Ética no Serviço Público"
    elif 21 <= numero <= 23:
        return "Noções de Direito Constitucional"
    elif 24 <= numero <= 26:
        return "Noções de Direito Administrativo"
    elif numero >= 27:
        return "Conhecimentos Específicos de TI"
    else:
        return "Tema indefinido"
