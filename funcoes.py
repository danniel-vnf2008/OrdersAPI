# Decorador é uma função que recebe como parametro outra funcção

from curses import wrapper


def meu_decorador(funcao):
    def wrapper(*args, **kwargs):
        print("Antes da execução da função")
        funcao(*args, **kwargs)
        print("Depois da execução da função")
    return wrapper

@meu_decorador
def saudar(nome):
    print(f"Olá, seja bem-vindo a sala C8, {nome}")

saudar("SenhorRoblox")

def saudacao(nome="", sala=""):
    if nome != "":
        print(f"Olá, seja bem-vindo a sala C8, {nome}")
    else:
        print("Olá, seja bem-vindo a sala C8")
    print(f"Olá, seja bem-vindo a sala C8, {nome}")

saudacao("SenhorRoblox")
saudacao()

# Parâmetros não nomeados (5,3,1)
# Parâmetros nomeados (v1=5, v2=3, v3=1)
def somar(*valores):
    soma = 0
    for valor in valores:
        soma = soma + valor
    return soma

s1 = somar(5, 3, 1)
s2 = somar(5, 3, 1, 2, 4)
lista = [5, 3, 1, 2, 4]
s3 = somar(*lista) # Desempacota os valores da lista
print(s1, s2, s3)

def mostrar(**dados):
    for chave, valor in dados.items():
        print(f"{chave}: {valor}", end=" ")
    print()

mostrar(nome="SenhorRoblox", idade=25, altura=1.75)
d = {"nome": "Ana", "idade": 85, "altura": 1.68}
mostrar(**d) # Desempacota os valores do dicionário

