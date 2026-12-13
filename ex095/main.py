jogadores = []

while True:
    nome = input("Digite o nome do jogador: ")
    partidas = int(input(f"Quantas partidas {nome} jogou? "))

    gols = []
    for x in range(0, partidas):
        gol = int(input(f"Quantos gols na partida {x+1}? "))
        gols.append(gol)

    jogadores.append(dict(nome = nome, partidas = partidas, gols = gols, total = sum(gols)))

    continuar = input("Deseja continuar? [S/N] ").upper()
    
    if continuar == "N":
        break
    print("-"*30)

print("-="*15)

while True:
    print(f"{"pos"} {"nome":<6} {"gols":>9} {"total":>9}")
    print("-"*30)
    for cod, jogador in enumerate (jogadores):
        print(f"{cod+1} {jogador['nome']} {str(jogador['gols']):>12} {jogador['total']:>7}")

    analise = int(input("Quer saber informações de qual jogador(pos): "))
    if analise > len(jogadores) or analise < 0:
        print("Jogador não encontrado!!!")
    else:
        print("-"*30)
        print(F"--LEVANTAMENTO DO JOGADOR {jogadores[analise-1]["nome"]}:")

        for partida in range(0, len(jogadores[analise-1]["gols"])):
            print(f"--Na partida {partida+1} ele fez {jogadores[analise-1]["gols"][partida]} gols")
    print("-="*15)
    while True:
        continuar = input("Deseja continuar? [S/N]").upper()
        if continuar in ["S", "N"]:
            break
    if continuar == "N":
        break

print("==Fim do programa==")