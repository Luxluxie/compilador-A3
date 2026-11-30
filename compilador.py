import json
import os
from lexer import lexer
from parser import parser
from semantica import semantica

def compilar(codigo_fonte, obstaculos, nome_arquivo_saida="programa_compilado.json"):
    # 1. Fase Léxica
    tokens = lexer(codigo_fonte)
    for tipo, valor in tokens:
        if tipo == "ERRO":
            return f"Erro Léxico: caractere inválido '{valor}'"

    # 2. Fase Sintática
    instrucoes, erro_sintatico = parser(tokens)
    if erro_sintatico:
        return f"Erro Sintático: {erro_sintatico}"

    # 3. Fase Semântica
    erros_semanticos, trajeto = semantica(instrucoes, obstaculos)
    if erros_semanticos:
        return f"Erro Semântico: {erros_semanticos[0]}"

    # 4. Geração de Código (Montar o dicionário)
    dados_compilados = {
        "status": "sucesso",
        "codigo_fonte_original": codigo_fonte,
        "instrucoes": instrucoes,        # Ex: [["M", 3], ["G", "D"]]
        "trajeto_esperado": trajeto,     # As coordenadas por onde ele deve passar
        "obstaculos_configurados": list(obstaculos)
    }

    # 5. Salvando no arquivo (caminho absoluto)
    pasta_atual = os.path.dirname(os.path.abspath(__file__))
    caminho_final = os.path.join(pasta_atual, nome_arquivo_saida)

    try:
        with open(caminho_final, "w", encoding="utf-8") as arquivo:
            json.dump(dados_compilados, arquivo, indent=4, ensure_ascii=False)
        return f"Sucesso! Código compilado e salvo em '{caminho_final}'."
    except Exception as e:
        return f"Erro ao salvar o arquivo: {e}"