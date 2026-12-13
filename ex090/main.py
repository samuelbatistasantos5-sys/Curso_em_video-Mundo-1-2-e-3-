aluno = {}

aluno["nome"] = input("Nome do aluno: ")
aluno["media"] = float(input(f"Digite a media de {aluno['nome']}: "))

if aluno["media"] >= 7.0:
    aluno["situaçao"] = "Aprovado"
elif 5 <= aluno["media"] < 7:
    aluno["situaçao"] = "Recuperação"
else:
    aluno["situaçao"] = "Reprovado"

for chave, item in aluno.items():
    print(f"- {chave} é igual a {item}")
