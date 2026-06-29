# Solução completa — tudo manual, sem bibliotecas.
# Lemos o CSV com split(), construímos o HTML como string e salvamos.

# Passo 1: ler o CSV e separar cabeçalho dos dados
with open("produtos.csv", encoding="utf-8") as arquivo:
    linhas = arquivo.readlines()

cabecalho = linhas[0].strip().split(",")
dados = linhas[1:]

# Passo 2: montar o HTML como string, sem indentação
html = "<html>"
html += "<head><meta charset='utf-8'><title>Produtos</title></head>"
html += "<body>"
html += "<h1>Lista de Produtos</h1>"
html += "<table border='1'>"

# Linha de cabeçalho: percorre a lista e envolve cada nome em <th>
html += "<tr>"
for campo in cabecalho:
    html += "<th>" + campo + "</th>"
html += "</tr>"

# Linhas de dados: cada linha do CSV vira um <tr>, cada campo vira um <td>
for linha in dados:
    campos = linha.strip().split(",")
    html += "<tr>"
    for campo in campos:
        html += "<td>" + campo + "</td>"
    html += "</tr>"

html += "</table>"
html += "</body>"
html += "</html>"

# Passo 3: salvar o HTML no arquivo de saída
with open("produtos.html", "w", encoding="utf-8") as arquivo:
    arquivo.write(html)

print("produtos.html gerado.")


# --- Por que isso funciona para qualquer CSV? ---

# O loop do cabeçalho gera os <th> dinamicamente — não precisa saber de
# antemão quantas colunas existem. O mesmo vale para as linhas de dados.
# Se amanhã o CSV ganhar uma coluna nova, o programa já a inclui no HTML.

# Limitação: e se um campo tiver vírgula dentro?
# Por exemplo: "São Paulo, SP". O split(",") quebraria em dois campos errados.
# A seção D mostra como resolver isso com o módulo csv.
