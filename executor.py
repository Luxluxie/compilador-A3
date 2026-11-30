import json
import os
import time

def executar(nome_arquivo_json="programa_compilado.json"):
    pasta_atual = os.path.dirname(os.path.abspath(__file__))
    caminho = os.path.join(pasta_atual, nome_arquivo_json)
    
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            dados = json.load(f)
    except FileNotFoundError:
        print("Erro: Arquivo compilado não encontrado. Compile o código primeiro!")
        return

    trajeto = dados["trajeto_esperado"]
    obstaculos = set(tuple(obs) for obs in dados["obstaculos_configurados"])
    
    # Limpa a tela antes de começar
    os.system('cls' if os.name == 'nt' else 'clear')

    for posicao_atual in trajeto:
        # Limpa a tela a cada passo para dar sensação de animação
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"--- Passo: {posicao_atual} ---")
        
        # Converte a posição atual (que vem como lista do JSON) para tupla
        pos_atual_tupla = tuple(posicao_atual)
        
        for y in range(4, -1, -1):
            linha = ""
            for x in range(5):
                if (x, y) == pos_atual_tupla:
                    linha += "R "  # Rover
                elif (x, y) in obstaculos:
                    linha += "X "  # Obstáculo
                else:
                    linha += ". "  # Vazio
            print(linha)
        
        # Pausa de 0.5 segundos para dar tempo de ver o rover andando
        time.sleep(0.5)

if __name__ == "__main__":
    executar()


def desenhar_grid(posicao_rover=(0, 0), obstaculos=None):
    if obstaculos is None:
        obstaculos = {(2, 2), (3, 1), (1, 3)}
    
    print("  Mapa do Grid (5x5)  ")
    print("  R = Rover | X = Obstáculo\n")
    
    for y in range(4, -1, -1):
        linha = ""
        for x in range(5):
            if (x, y) == posicao_rover:
                linha += "R "
            elif (x, y) in obstaculos:
                linha += "X "
            else:
                linha += ". "
        print(linha)
    print()