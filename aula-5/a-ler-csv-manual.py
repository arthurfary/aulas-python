# CSV significa Comma-Separated Values (valores separados por vírgula).
# É um arquivo de texto comum — podemos abri-lo com open() como qualquer outro.

with open("produtos.csv") as arquivo:
    linhas = arquivo.readlines()

# A primeira linha costuma ser o cabeçalho: os nomes das colunas.
# .strip() remove o "\n" do final, .split(",") separa pelo vírgula.
cabecalho = linhas[0].strip().split(",")
print("Colunas:", cabecalho)
# ['nome', 'preco', 'quantidade']


# linhas[1:] é uma fatia (slice) que pega do segundo elemento em diante,
# ou seja, os dados, ignorando o cabeçalho.
dados = linhas[1:]

print("\nDados:")
for linha in dados:
    campos = linha.strip().split(",")
    print(campos)
# ['Notebook', '3500.00', '10']
# ['Mouse', '89.90', '50']
# ...


# Para acessar campos específicos, usamos o índice da lista:
print("\nApenas nomes e preços:")
for linha in dados:
    campos = linha.strip().split(",")
    nome = campos[0]
    preco = campos[1]
    print(nome, "->", preco)


# Podemos combinar zip() com o cabeçalho para criar um dicionário por linha —
# a mesma ideia do DictReader, mas feita na mão.
print("\nComo dicionários:")
for linha in dados:
    campos = linha.strip().split(",")
    produto = dict(zip(cabecalho, campos))
    print(produto)
# {'nome': 'Notebook', 'preco': '3500.00', 'quantidade': '10'}
