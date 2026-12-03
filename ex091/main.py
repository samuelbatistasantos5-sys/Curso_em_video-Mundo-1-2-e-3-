from random import randint
from time import sleep

jogadores = {
    'jogador1': randint(1,6),
    'jogador2': randint(1,6),
    'jogador3': randint(1,6),
    'jogador4': randint(1,6),
    }

print(f'{"SORTEANDO DADOS":=^30}')
for jogador, dados in jogadores.items():
    print(f" O {jogador} tirou {dados}")
    sleep(1)

print(f'{"RANKING":=^30}')

naordem = dict(sorted(jogadores.items(), key=lambda item: item[1], reverse=True
))

for jogador, dados in naordem.items():
    print(f" O {jogador} tirou {dados}")
    sleep(1)

print("="*30)

