import random

dados = {
    "MOEDA": [1, 2],
    "D4": [1, 2, 3, 4],
    "D6": [1, 2, 3, 4, 5, 6],
    "D8": [1, 2, 3, 4, 5, 6, 7, 8],
    "D10": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "D12": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
    "D20": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
}

def girar_dado(dados):
    print("---Simulador de Dados---")
    print("Opções disponíveis", ", ".join(dados.keys()))
    print("Digite o nome do dado ou 'sair' para encerrar")
    
    while True:
        dado_selecionado = input("Escolha o dado: ").strip().upper()

        if dado_selecionado.lower() == 'sair':
            print("Cabo fi")
            break
    
        if dado_selecionado in dados:

            resultado = random.choice(dados[dado_selecionado])

            if dado_selecionado == "MOEDA":
                resultado = "Cara" if resultado == 1 else "Coroa"
        
            print(f"Resultado do {dado_selecionado}: {resultado}")
        else:
            print("Dado inválido!")

girar_dado(dados)

