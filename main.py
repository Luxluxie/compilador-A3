from lexer import lexer
from parser import parser
from semantica import semantica
from compilador import compilar
from executor import desenhar_grid, executar 

if __name__ == "__main__":
    print("--- HoverCompiler ---")
    
    obstaculos = {(2, 2), (3, 1), (1, 3)}
    
    # --- DESENHA O MAPA INICIAL AQUI ---
    desenhar_grid(posicao_rover=(0, 0), obstaculos=obstaculos)
    # -----------------------------------
    
    codigo_fonte = input("escreva seu comando: ")
    
    print(f"Compilando: {codigo_fonte}")
    resultado = compilar(codigo_fonte, obstaculos)
    print(resultado)
    
    # Opcional: Perguntar se quer executar logo após compilar
    if "Sucesso" in resultado:
        opcao = input("Deseja executar o trajeto? (s/n): ")
        if opcao.lower() == 's':
            executar()