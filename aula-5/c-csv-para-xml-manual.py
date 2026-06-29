# Solução completa — tudo manual, sem bibliotecas.
# Lemos o CSV com split(), construímos o XML como string e salvamos.

# Passo 1: ler o CSV e separar cabeçalho dos dados
with open("produtos.csv", encoding="utf-8") as arquivo:
    linhas = arquivo.readlines()

cabecalho = linhas[0].strip().split(",")
dados = linhas[1:]

# Passo 2: montar o XML como string, sem indentação
xml = "<?xml version='1.0' encoding='utf-8'?>"
xml += "<produtos>"

for linha in dados:
    campos = linha.strip().split(",")
    xml += "<produto>"

    # zip(cabecalho, campos) emparelha cada nome de coluna com seu valor.
    # Com isso, construímos as tags dinamicamente — funciona com qualquer CSV,
    # sem depender de saber de antemão quantas colunas existem.
    for tag, valor in zip(cabecalho, campos):
        xml += "<" + tag + ">" + valor + "</" + tag + ">"

    xml += "</produto>"

xml += "</produtos>"

# Passo 3: salvar o XML no arquivo de saída
with open("produtos.xml", "w", encoding="utf-8") as arquivo:
    arquivo.write(xml)

print("produtos.xml gerado.")


# --- A limitação da abordagem manual ---

# E se um valor contiver os caracteres especiais do XML: < > & " ' ?
# Por exemplo, se o nome do produto fosse: Notebook Pro & Ultra <edição especial>
# A tag gerada seria:
#   <nome>Notebook Pro & Ultra <edição especial></nome>
#
# Isso é XML inválido — o parser não consegue distinguir o < do valor
# do < que abre uma tag. O arquivo seria rejeitado.
#
# Na abordagem manual, teríamos que escapar manualmente:
#   & -> &amp;
#   < -> &lt;
#   > -> &gt;
#
# A seção D mostra como o módulo xml.etree.ElementTree faz isso automaticamente.
