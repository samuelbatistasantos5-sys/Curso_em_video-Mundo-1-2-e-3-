def area(a, b):
    area = a*b
    print(f"A área do terreno {a}x{b} é {area}m²")

largura = float(input("Digite a largura(m): "))
comprimento = float(input("Digite o comprimento (m): "))

area(largura, comprimento)