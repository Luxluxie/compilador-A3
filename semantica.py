
# semantica.py

GRID_TAMANHO = 5

DIRECOES = [
    (1, 0),    # Leste
    (0, 1),    # Norte
    (-1, 0),   # Oeste
    (0, -1)    # Sul
]

POSICAO_INICIAL = (0, 0)
DIRECAO_INICIAL = 0


def simular(instrucoes, obstaculos):

    # Estado inicial do rover
    x, y = POSICAO_INICIAL
    direcao = DIRECAO_INICIAL

    obstaculos = set(obstaculos)

    # trajeto inicial
    trajeto = [(x, y)]

    erros = []

    # Verifica se existe um obstáculo inicial
    if (x, y) in obstaculos:
        erros.append(
            "Posição inicial inválida: existe um obstáculo em (0, 0)."
        )
        return erros, trajeto

    # Loop percorre todas as instruçoes
    for numero, instrucao in enumerate(instrucoes, start=1):

        # Verifica o formato da instrução
        if not isinstance(instrucao, tuple) or len(instrucao) != 2:
            erros.append(
                f"Instrução {numero}: formato inválido."
            )
            return erros, trajeto

        comando, valor = instrucao

        # Comando movimentar
        if comando == "M":

            # Valida o argumento do movimento
            if type(valor) is not int:
                erros.append(
                    f"Instrução {numero}: "
                    "movimento precisa receber um número inteiro."
                )
                return erros, trajeto

            elif valor < 1 or valor > 5:
                erros.append(
                    f"Instrução {numero}: "
                    "movimento deve estar entre 1 e 5."
                )
                return erros, trajeto

            # Obtém o deslocamento da direção atual
            dx, dy = DIRECOES[direcao]

            # Move uma casa por vez
            for passo in range(valor):

                novo_x = x + dx
                novo_y = y + dy

                # Verifica se saiu do grid
                if not (
                    0 <= novo_x < GRID_TAMANHO
                    and 0 <= novo_y < GRID_TAMANHO
                ):
                    erros.append(
                        f"Instrução {numero}: "
                        f"rover saiu do grid em ({novo_x}, {novo_y})."
                    )
                    return erros, trajeto

                # Verifica se encontrou um obstáculo
                if (novo_x, novo_y) in obstaculos:
                    erros.append(
                        f"Instrução {numero}: "
                        f"colisão com obstáculo em ({novo_x}, {novo_y})."
                    )
                    return erros, trajeto

                # Atualiza a posição após as verificações
                x, y = novo_x, novo_y

                # Registra a posição
                trajeto.append((x, y))

        # Comando girar
        elif comando == "G":

            if valor == "D":
                # Gira pra direita
                direcao = (direcao - 1) % 4

            elif valor == "E":
                # Gira pra esquerda
                direcao = (direcao + 1) % 4

            elif valor == "T":
                # Gira pra tras (180 graus)
                direcao = (direcao + 2) % 4

            else:
                erros.append(
                    f"Instrução {numero}: "
                    "direção de giro inválida."
                )
                return erros, trajeto
        # comando desconhecido
        else:
            erros.append(
                f"Instrução {numero}: "
                f"comando desconhecido '{comando}'."
            )
            return erros, trajeto

    return erros, trajeto


def semantica(instrucoes, obstaculos):

    erros, trajeto = simular(instrucoes, obstaculos)

    return erros, trajeto
