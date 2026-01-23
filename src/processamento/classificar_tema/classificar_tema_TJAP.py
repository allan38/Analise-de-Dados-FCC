def classificar_tema_tjap(numero) -> str:
    if 1 <= numero <= 18:
        return "Língua Portuguesa"
    elif 19 <= numero <= 22:
        return "Noções de Direito Constitucional"
    elif 23 <= numero <= 30:
        return "Noções de Direito Administrativo"
    elif 31 <= numero <= 60:
        return "Conhecimentos Específicos de TI"
    else:
        return "Tema indefinido"
