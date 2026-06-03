# A estrutura de dados mais importante do Python, em minha opinião, é a lista.

minha_lista = ["dado", 2, "banana"]

# As listas do python possuem tipagem dinâmica, então podem conter quaisquer tipos de variáveis.
# (embora, como convenção, usa-se geralmente apenas uma tipagem consistente na lista: )

minha_lista = ["Banana", "Maçã", "Laranja"]

minha_lista = [10, 20, 30]

minha_lista_complexa = [[1, 2], [3, 4], [5, 6]]

# para acessar os dados na lista use os colchetes

print(minha_lista[2])  # banana

print(minha_lista_complexa[2][0])  # 3


# Outras variáveis complexas existem, tais como dicts, sets e objetos.

# Dicts:
# dicionários são estruturas de dados chave-valor (key-value), comummente
# usadas em estruturas como JSON

meu_dict = {"hello": "World", 1: "python"}
print(meu_dict["hello"])

# Sets:
# sets são muito utilizados, são como listas porém:
# - não aceitam duplicatas
# - não preservam ordem
# Logicas de set, quando programas corretamente, são MUITO rápidas

meu_set = {"hello", "world", "python"}
print("hello" in meu_set)  # Booleana


# Objetos:
# Objetos (classes) são muito utilizados para estruturas orientadas a objetos
# O seguinte exemplo demonstra uma funcionalidade básica de classes, usando-as
# para resumir uma estrutura complexa (com duas variáveis) em uma (CompVar)


class CompVar:
    x = ""
    y = ""


meu_obj = CompVar()

meu_obj.x = "Banana"
meu_obj.y = "Apple"

print("I like " + meu_obj.x + " and " + meu_obj.y)
