from time import sleep

def contagem(a, b, c):
    print("="*30)
    #Esse if e else serve serve apenas para na mensagem de saída não saia como negatvo(ex: -2 se torna 2)
    if c < 0:
        pas = -c
    else:
        pas = c

    if c == 0:
        c = 1
        pas = c
    print(f"contagem de {a} até {b} de {pas} em {pas}")
    print("-"*30)

    if b >= 0:
        #Esse b+c serve para a contagem ir até o ultimo número
        for x in range(a, b+c, c):
            sleep(0.4)
            print(f"{x}", end=" ", flush=True)
        print("fim!")
    else:
        for x in range(a, b-c, -c):
            sleep(0.4)
            if x > b:
                print(f"{x}", end=" ", flush=True)
        print("fim!")

    if c == 0:
        if b < 0:
            for x in range(a, b-c, 1):
                sleep(0.4)
                if x > b:
                    print(f"{x}", end=" ", flush=True)
        else:
            for x in range(a, b+c, c):
                sleep(0.4)
                print(f"{x}", end=" ", flush=True)
            print("fim!")

contagem(1,10,1)
contagem(10, 0, -2)

print("="*30)
print("Agora é sua vez! Personalize sua lista: ")
inicio = int(input("Início: "))
fim = int(input("Fim: "))
passo = int(input("Passo: "))

contagem(inicio, fim, passo)