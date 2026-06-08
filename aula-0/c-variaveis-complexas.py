# -- Listas ------------------------------------------------------------------
# Coleção ordenada, aceita qualquer tipo, indexada a partir de 0.

minha_lista = ["dado", 2, "banana"]

# Por convenção, prefira listas de um único tipo.
minha_lista = ["Banana", "Maçã", "Laranja"]
minha_lista = [10, 20, 30]
minha_lista_complexa = [[1, 2], [3, 4], [5, 6]]

print(minha_lista[2])              # 30
print(minha_lista_complexa[2][0])  # 5

# Métodos úteis: append(), remove(), len(), minha_lista[1:3] (slice)
# Índices negativos contam do final: minha_lista[-1] → 30


# -- Dicts -------------------------------------------------------------------
# Pares chave-valor. Chave pode ser qualquer tipo imutável (str, int…).

meu_dict = {"hello": "World", 1: "python"}
print(meu_dict["hello"])

# meu_dict["chave"] = valor        → adiciona ou atualiza
# meu_dict.get("chave", fallback)  → sem KeyError se a chave não existir


# -- Sets --------------------------------------------------------------------
# Sem duplicatas, sem ordem garantida. Verificação de pertencimento é O(1).

meu_set = {"hello", "world", "python"}
print("hello" in meu_set)  # True (booleana)

# set(lista) remove duplicatas de uma lista.
# Operações: |  união   &  interseção   -  diferença


# -- Classes -----------------------------------------------------------------
# Permitem agrupar dados (atributos) e comportamento (métodos) em um objeto.
# O exemplo abaixo usa a forma mais básica — sem __init__.

class CompVar:
    x = ""
    y = ""


meu_obj = CompVar()

meu_obj.x = "Banana"
meu_obj.y = "Apple"

print("I like " + meu_obj.x + " and " + meu_obj.y)

# Cada instância é independente:
# outro_obj = CompVar()
# outro_obj.x = "Mango"
