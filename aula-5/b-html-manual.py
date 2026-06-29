# HTML é um arquivo de texto com tags que estruturam o conteúdo.
# Como é texto, podemos escrevê-lo com o .write() já conhecido da Aula 3.
# A estratégia mais simples: construir uma string e concatenar as tags.
# Não usamos indentação no HTML — o navegador não liga para isso.

html = "<html>"
html += "<head><meta charset='utf-8'><title>Minha Página</title></head>"
html += "<body>"
html += "<h1>Lista de Produtos</h1>"
html += "</body>"
html += "</html>"

with open("exemplo.html", "w", encoding="utf-8") as arquivo:
    arquivo.write(html)

print("exemplo.html gerado. Abra no navegador para ver.")


# --- Tabelas em HTML ---

# As tags essenciais para uma tabela são:
#   <table>   define a tabela inteira
#   <tr>      table row: uma linha da tabela
#   <th>      table header: célula de cabeçalho (negrito por padrão)
#   <td>      table data: célula de dado comum
#
# O atributo border="1" na <table> faz aparecer as bordas.
# Sem ele, a tabela fica invisível.

html = "<html>"
html += "<head><meta charset='utf-8'><title>Produtos</title></head>"
html += "<body>"
html += "<h1>Produtos</h1>"
html += "<table border='1'>"

# Linha de cabeçalho
html += "<tr>"
html += "<th>Nome</th>"
html += "<th>Preço</th>"
html += "<th>Quantidade</th>"
html += "</tr>"

# Linha de dado (cada produto é um <tr> com três <td>)
html += "<tr>"
html += "<td>Notebook</td>"
html += "<td>3500.00</td>"
html += "<td>10</td>"
html += "</tr>"

html += "<tr>"
html += "<td>Mouse</td>"
html += "<td>89.90</td>"
html += "<td>50</td>"
html += "</tr>"

html += "</table>"
html += "</body>"
html += "</html>"

with open("tabela.html", "w", encoding="utf-8") as arquivo:
    arquivo.write(html)

print("tabela.html gerado. Abra no navegador para ver.")

# Note: o HTML salvo em disco fica tudo em uma linha só — sem quebras, sem
# indentação. O navegador renderiza igual; quem lê é a máquina, não humanos.
