nome = {'nome': input("Digite o nome do aluno: ")}
media = {'media': float(input("Digite a média do alubo: "))}

if media["media"] >= 7:
    situacao = "Aprovado"
else:
    situacao = "Reprovado"
aprovacao = {'situação': situacao }   


print(f"Nome: {nome['nome']}")
print(f"A media de {nome['nome']}: {media['media']}")
print(f"A situação do aluno é {aprovacao['situação']}")