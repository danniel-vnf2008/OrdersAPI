formador= {
    "nome": "Reginaldo",
    "curso": "Criação de APIs",
    "duracao": 50
}

# imprimindo o dicionário
print(formador)

#imprimindo o nome do formador
print(formador["nome"])

# Devolve o tipo de valor da chave "nome"
print(type(formador["nome"]))

#Alterando o valor da chave "nome"
formador["duracao"] = 75

# Adicionando uma nova chave ao dicionário
formador["sexo"] = "Masculino"

alunos = {
    "edgar": {"idade": 25, "cidade": "Grande Porto", "notas": [10, 19, 18]},
    "joana": {"idade": 22, "cidade": "Lisboa", "notas": [19, 18, 17]},
    "maria": {"idade": 16, "cidade": "Andorra-a-vella", "notas": [18, 17, 16]}
}

# Nº de alunos do Porto
alunos_porto = 0
for dados in alunos.values():
    if dados["cidade"] == "Grande Porto":
        alunos_porto += 1
print(f"Nº de alunos do Porto: {alunos_porto}")

# Listar o aluno e a nota mais alta do aluno
aluno = ""
nota_maxima = 0
for formando, dados in alunos.items():
    if max(dados["notas"]) > nota_maxima:
        nota_maxima = max(dados["notas"])
        aluno = formando
print(f"O aluno com a nota mais alta é {aluno} com a nota {nota_maxima}")


# Listar os alunos
for aluno in alunos.keys():
    print(aluno, end=" ")

#x = 8
#if isinstance(x, int):
#    print("Class correta")
#    else:
#    print("Class incorreta")

# dictionary comprehension
alunos_do_porto = {aluno: dados for aluno, dados in alunos.items() if dados["cidade"] == "Grande Porto"}