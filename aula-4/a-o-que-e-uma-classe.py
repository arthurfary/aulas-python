# Uma classe é um molde para criar objetos que agrupam dados e comportamento.
# O nome de uma classe segue a convenção PascalCase (cada palavra começa com maiúscula).

class ContaBancaria:
    def __init__(self, titular):
        # __init__ é o construtor: roda automaticamente ao criar uma instância.
        # self representa o objeto sendo criado.
        # self.titular e self.saldo são atributos — dados vinculados ao objeto.
        self.titular = titular
        self.saldo = 0.0   # toda conta começa com saldo zero


# Criando instâncias: chamamos a classe como se fosse uma função.
conta1 = ContaBancaria("Maria")
conta2 = ContaBancaria("Pedro")
conta3 = ContaBancaria("Jonas")

# Acessando atributos com o ponto.
print(conta1.titular)   # Maria
print(conta2.saldo)     # 0.0


# Cada instância é independente — alterar uma não afeta as outras.
conta1.saldo = 1500.0
print(conta1.saldo)   # 1500.0
print(conta2.saldo)   # 0.0   ← inalterado


# Comparando com o que já conhecemos: antes usávamos dicionários.
conta_dict = {"titular": "Maria", "saldo": 1500.0}

# A classe tem as mesmas informações, mas também poderá ter comportamento
# (métodos), como veremos nos próximos exemplos.


# Revisitando o exercício de pessoas da Aula 2:
# antes, uma função retornava um dicionário.
# Agora, podemos retornar uma instância.

class Contato:
    def __init__(self, nome, telefone):
        self.nome = nome
        self.telefone = telefone


def cadastrar_contato():
    nome = input("Nome: ")
    telefone = input("Telefone: ")
    return Contato(nome, telefone)


contatos = []
for _ in range(2):
    contatos.append(cadastrar_contato())

for c in contatos:
    print(f"{c.nome}: {c.telefone}")
