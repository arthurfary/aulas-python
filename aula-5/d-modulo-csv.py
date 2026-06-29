# O módulo csv faz parte da biblioteca padrão do Python — não precisa instalar nada.
# "import" carrega o módulo e nos dá acesso a tudo que ele oferece.
import csv


# --- csv.reader: lê linha a linha como lista ---

# A grande vantagem sobre split(",") é que o módulo trata casos especiais:
# se um campo contém vírgula, ele deve vir entre aspas no CSV:
#   nome,cidade
#   João,"São Paulo, SP"
# split(",") quebraria "São Paulo, SP" em dois campos. csv.reader não — ele
# entende as aspas e trata o trecho como um único campo.

with open("produtos.csv", encoding="utf-8") as arquivo:
    leitor = csv.reader(arquivo)
    cabecalho = next(leitor)   # next() avança uma posição no iterador e retorna
    print("Colunas:", cabecalho)
    for linha in leitor:       # agora itera só pelos dados, sem o cabeçalho
        print(linha)


# --- csv.DictReader: cada linha como dicionário ---

# DictReader usa o cabeçalho como chave automaticamente — linha["nome"] em vez
# de linha[0]. Muito mais legível, especialmente com muitas colunas.

print()

with open("produtos.csv", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        print(linha["nome"], "->", linha["preco"])


# --- Solução completa usando DictReader ---

# DictReader lê o cabeçalho automaticamente. Podemos acessar os nomes das
# colunas com leitor.fieldnames depois de converter o iterador para lista.

with open("produtos.csv", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    campos = leitor.fieldnames    # acessa o cabeçalho (lista de nomes das colunas)
    dados = list(leitor)          # converte o restante do iterador para lista

# Montamos o HTML exatamente como antes — a única diferença é que agora
# acessamos cada campo pelo nome, não pelo índice.
html = "<html>"
html += "<head><meta charset='utf-8'><title>Produtos</title></head>"
html += "<body>"
html += "<h1>Lista de Produtos</h1>"
html += "<table border='1'>"

html += "<tr>"
for campo in campos:
    html += "<th>" + campo + "</th>"
html += "</tr>"

for linha in dados:
    html += "<tr>"
    for campo in campos:
        html += "<td>" + linha[campo] + "</td>"   # linha[campo] em vez de linha[i]
    html += "</tr>"

html += "</table>"
html += "</body>"
html += "</html>"

with open("produtos_csv_module.html", "w", encoding="utf-8") as arquivo:
    arquivo.write(html)

print("\nprodutos_csv_module.html gerado.")
