from time import sleep

def maior(*num):
    print("-="*20)
    print("Analisando os valores passados...")
    numeros = num

    if len(numeros) > 0:
        maiorvalor = max(numeros)
   
        for x in numeros:
            print(f"{x}", end=" ", flush=True)
            sleep(0.4)
        print(f"foram informados {len(numeros)} valores ao todo")

        print(f"O maior valor informado foi {maiorvalor}")
    else:
        print(f"foram informados {len(numeros)} valores ao todo")
        
        print(f"O maior valor informado foi nenhum")


maior(2,9,4,5,7,1)
maior(4,7,0)
maior(1,2)
maior(6)
maior()