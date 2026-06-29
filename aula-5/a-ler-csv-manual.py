# CSV significa Comma-Separated Values (valores separados por vírgula).
# É um arquivo de texto comum — podemos abri-lo com open() como qualquer outro.

with open("produtos.csv", encoding="utf-8") as arquivo:
    linhas = arquivo.readlines()

# A primeira linha costuma ser o cabeçalho: os nomes das colunas.
# .strip() remove o "\n" do final, .split(",") separa pelo vírgula.
cabecalho = linhas[0].strip().split(",")
print("Colunas:", cabecalho)
# ['nome', 'preco', 'quantidade']


# linhas[1:] é uma fatia (slice) que pega do segundo elemento em diante,
# ou seja, os dados, ignorando o cabeçalho.
dados = linhas[1:]

print("\nDados brutos:")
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


# zip(cabecalho, campos) emparelha cada nome de coluna com o valor correspondente.
# zip(["nome", "preco"], ["Notebook", "3500.00"]) -> [("nome", "Notebook"), ...]
# Com isso, podemos iterar sobre pares (nome_coluna, valor) — útil para gerar XML.
print("\nPares coluna → valor:")
for linha in dados:
    campos = linha.strip().split(",")
    for tag, valor in zip(cabecalho, campos):
        print(tag, "=", valor)
    print()
