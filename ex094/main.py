pessoas = []

while True:
    dados = {}
    dados["nome"] = input("Nome: ")
    while True:
        sexo = input("Sexo: [M/F]").title()
        if sexo in ["M", "F"]:
            break
    dados["sexo"] = sexo
    dados["idade"] = int(input("Idade: "))
    pessoas.append(dados)
    while True:
        continuar = input("Deseja continuar? [S/N]").title()
        if continuar in ["S", "N"]:
            break
    if continuar == "N":
        break
print("-="*30)

print(f"- O grupo tem {len(pessoas)} pessoas")

somamedia = 0

for pessoa in pessoas:
    for chave, dado in pessoa.items():
        if chave == "idade":
            somamedia += dado

media = somamedia/(len(pessoas))
print(f"- A média de idade do grupo é de {media}")

print(f"- As mulheres cadstradas foram: ", end=" ")
for pessoa in pessoas:
    for chave, dado in pessoa.items():
        if chave == "sexo":
            if dado == "F":
                    print(pessoa["nome"], end=" ")
print()

print(f"- A lista de pessoas acima da média do grupo: ")
for pessoa in pessoas:
    for chave, dado in pessoa.items():
        if chave == "idade":
            if dado > media:
                print(f"    nome = {pessoa["nome"]}; sexo = {pessoa["sexo"]}: idade = {pessoa["idade"]}")

print("FIM DO PROGRAMA")