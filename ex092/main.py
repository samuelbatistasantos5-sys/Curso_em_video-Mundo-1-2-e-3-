from datetime import date

ano_atual = date.today().year


dados = {}

dados["nome"] = input("Digite seu nome: ")
while True:
    ano_de_nascimento = int(input("Digite sua data de nascimento: "))
    if len(str(ano_de_nascimento)) == 4:
        break
    else:
        print("Digite um ano de nascimento válido! (4 digitos)")
dados["idade"] = ano_atual - ano_de_nascimento

ctps = int(input("Digite o número da sua carteira de trabalho: (Digite 0 se não tiver)"))
dados["ctps"] = ctps

if ctps != 0:
    while True:
        ano_contratacao = int(input("Digite o ano de contratação: "))
        if len(str(ano_contratacao)) == 4:
            break
    
    dados["contratação"] = ano_contratacao


    salario = int(input("Digite o seu salário atual: "))
    dados["salario"] = salario

    aposentaria = 35 - (ano_atual - ano_contratacao) + dados["idade"]

    dados["aposentadoeia"] = aposentaria

print("-="*25)
for chaves, infor in dados.items():
    print(f"{chaves} tem o valor {infor}")
    
