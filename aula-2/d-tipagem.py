# Type hints (anotações de tipo) documentam o que a função espera receber e retornar.
# São completamente OPCIONAIS — Python as ignora em tempo de execução.
# O valor real é para quem lê o código e para ferramentas como editores e linters.

# Sem type hints:
def somar(a, b):
    return a + b

# Com type hints:
def somar_tipado(a: int, b: int) -> int:
    return a + b

# Ambas funcionam igual. A segunda deixa claro que espera dois inteiros
# e promete devolver um inteiro.

print(somar_tipado(3, 4))   # 7


# Sintaxe:
#   argumento: tipo
#   -> tipo_de_retorno

def apresentar(nome: str, idade: int) -> None:
    # -> None indica que a função não retorna nenhum valor útil.
    print(f"{nome} tem {idade} anos.")

apresentar("Maria", 20)


# Tipos mais usados: int, float, str, bool, list, dict

def calcular_media(notas: list) -> float:
    return sum(notas) / len(notas)

print(calcular_media([7, 8, 9]))   # 8.0


def e_maior_de_idade(idade: int) -> bool:
    return idade >= 18

print(e_maior_de_idade(17))   # False
print(e_maior_de_idade(20))   # True


# Atenção: Python NÃO impede que você passe o tipo errado.
# As anotações são uma convenção, não uma restrição da linguagem.

print(somar_tipado("oi", " mundo"))   # "oi mundo" — Python aceita sem erro
