def escreva(txt):
    tamanho = len(txt)
    print("="*(tamanho+1))
    print(txt)
    print("="*(tamanho+1))

frase = input("Escreva uma frase: ")
escreva(frase)