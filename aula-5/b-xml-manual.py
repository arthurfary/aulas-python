# XML (eXtensible Markup Language) é uma linguagem de marcação onde você define
# os próprios nomes das tags de acordo com os dados que quer representar.
# Como é texto puro, podemos gerá-lo concatenando strings, como fizemos com .write().

# --- Regras fundamentais do XML ---

# 1. Declaração XML: todo arquivo deve começar com essa linha.
#    Informa a versão do XML e o encoding usado.
xml = "<?xml version='1.0' encoding='utf-8'?>"

# 2. Elemento raiz único: todo o conteúdo deve estar dentro de um único elemento
#    que envolve tudo. Aqui chamamos de <produtos>.
xml += "<produtos>"

# 3. Toda tag aberta deve ser fechada. <nome>Notebook</nome> — note a tag de
#    fechamento com a barra. Diferente do HTML, o XML não tolera tags abertas.
xml += "<produto>"
xml += "<nome>Notebook</nome>"
xml += "<preco>3500.00</preco>"
xml += "<quantidade>10</quantidade>"
xml += "</produto>"

xml += "<produto>"
xml += "<nome>Mouse</nome>"
xml += "<preco>89.90</preco>"
xml += "<quantidade>50</quantidade>"
xml += "</produto>"

# Fechamos o elemento raiz por último.
xml += "</produtos>"

# Sem indentação — o XML fica tudo em uma linha, mas é completamente válido.
# Qualquer parser (leitor de XML) consegue processar normalmente.
with open("produtos.xml", "w", encoding="utf-8") as arquivo:
    arquivo.write(xml)

print("produtos.xml gerado.")
print("Conteúdo:", xml)


# --- Atributos em XML ---

# Além de conteúdo entre tags, elementos podem ter atributos — dados extras
# colocados dentro da tag de abertura.
#
# Com conteúdo:    <produto><nome>Notebook</nome></produto>
# Com atributo:   <produto categoria="eletronico">Notebook</produto>
# Ambos ao mesmo tempo também é válido.
#
# Não há regra rígida de quando usar um ou outro — é uma escolha de design.
# Uma convenção comum: metadados (id, categoria, tipo) viram atributos;
# dados de valor (nome, preço, descrição) viram conteúdo.

xml2 = "<?xml version='1.0' encoding='utf-8'?>"
xml2 += "<produtos>"
xml2 += "<produto id='1' categoria='informatica'>"
xml2 += "<nome>Notebook</nome>"
xml2 += "<preco>3500.00</preco>"
xml2 += "</produto>"
xml2 += "</produtos>"

with open("produtos_atributo.xml", "w", encoding="utf-8") as arquivo:
    arquivo.write(xml2)

print("produtos_atributo.xml gerado.")
