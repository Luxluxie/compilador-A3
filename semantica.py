def semantica(instrucoes):

    erros = []

    for comando, valor in instrucoes:

        # loop para verificar o comando mover
        if comando == "M":

            if not isinstance(valor, int):
                erros.append("O movimento recebe apenas numeros inteiros.")

            elif valor < 1 or valor > 5:
                erros.append("O movimento deve estar entre 1 e 5.")

        # verificar o comando girar
        elif comando == "G":

            if valor not in ("D", "E", "T"):
                erros.append("Direcao invalida.")

        else:
            erros.append(f"Comando desconhecido: {comando}")

    return erros
