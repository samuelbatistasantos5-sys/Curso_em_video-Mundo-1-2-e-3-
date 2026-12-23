from random import randint
from time import sleep
num = []

def sorteio(numeros):
    for x in range(5):
        numeros.append(randint(0,9))
    print(f"Sorteando 5 valores para a lista: ", end="")
    for n in numeros:
        print(n, end=" ",flush=True)
        sleep(0.4)
    print("FIM!")

def somar_par(list):
    soma = 0
    for x in list:
        if x%2 == 0:
            soma += x
    print(f"Somando os valores pares de {list}, temos {soma}")


        
sorteio(num)
somar_par(num)

