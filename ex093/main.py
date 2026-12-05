dados = {}

dados["nome"] = input("Nome do jogador: ")

jogos = int(input(f"Quantas partidas {dados['nome']} jogou? "))

listavazia = []
total = 0
for i in range(0,jogos):
    while True:
        gols = (input(f"Quantos gols ele marcou na partida {i+1}? "))
        if gols.isdigit():
            break
    listavazia.append(gols)

    if gols != "0":
        gols = int(gols)
        total += gols
        
dados["gols"] = listavazia
dados["total"] = total

print("-="*30)

for chave, items in dados.items():
    print(f"O campo {chave} tem o valor {items}")
print("-="*30)

print(f"O jogador {dados['nome']} jogou {jogos} partidas")

a = 0
for pontos in dados["gols"]:
    print(f"    => Na partida {a + 1}, fez {pontos} gols.")
    a += 1
print(f"Foi um total de {dados['total']} gols")