# Argumentos são os valores que a função recebe para trabalhar.
# Dentro da função, eles funcionam como variáveis locais.

def saudacao(nome):
    print("Olá,", nome)

saudacao("Maria")
saudacao("Pedro")


# Múltiplos argumentos: separados por vírgula.

def apresentar(nome, idade):
    print(f"{nome} tem {idade} anos.")

apresentar("Jonas", 20)
apresentar("Ana", 17)


# Valor padrão: torna o argumento opcional.
# Argumentos com padrão sempre vêm depois dos obrigatórios.

def saudacao_formal(nome, cumprimento="Olá"):
    print(f"{cumprimento}, {nome}!")

saudacao_formal("Maria")           # usa o padrão → "Olá, Maria!"
saudacao_formal("Pedro", "Oi")    # sobrescreve → "Oi, Pedro!"
saudacao_formal("Ana", "E aí")    # sobrescreve → "E aí, Ana!"


# Argumentos nomeados (keyword arguments):
# permitem passar valores fora de ordem usando o nome do argumento.

apresentar(idade=25, nome="Carla")


# Revisitando o exercício da Aula 0 com funções:
# antes, a lógica de saudar estava solta no código.
# Agora ela tem um nome e pode ser reutilizada.

alunos = ["Jonas", "Maria", "Pedro"]
idades = [20, 17, 22]

for aluno, idade in zip(alunos, idades):
    apresentar(aluno, idade)
