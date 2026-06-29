import csv
import xml.etree.ElementTree as ET

# Dois módulos da biblioteca padrão do Python — nenhum precisa de instalação.
# "as ET" é um alias: em vez de xml.etree.ElementTree.Element(...), escrevemos ET.Element(...)


# --- Parte 1: csv.DictReader (revisão rápida) ---

# csv.DictReader transforma cada linha em um dicionário, usando o cabeçalho como chave.
# Vantagem sobre split(","): lida corretamente com vírgulas dentro de campos entre aspas.

with open("produtos.csv", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    campos = leitor.fieldnames  # lista dos nomes das colunas
    dados = list(leitor)  # converte o iterador para lista de dicionários

print("Colunas:", campos)
print("Primeiro item:", dados[0])
# {'nome': 'Notebook', 'preco': '3500.00', 'quantidade': '10'}


# --- Parte 2: xml.etree.ElementTree ---

# ElementTree representa o XML como uma árvore de objetos em memória.
# Em vez de concatenar strings, criamos objetos que representam cada elemento.

# ET.Element(tag) cria um elemento. Equivale a <produtos> no XML final.
raiz = ET.Element("produtos")

# ET.SubElement(pai, tag) cria um elemento filho.
# O primeiro argumento é o elemento pai — onde o novo elemento será encaixado.
for linha in dados:
    produto = ET.SubElement(raiz, "produto")  # <produto> filho de <produtos>
    for campo in campos:
        filho = ET.SubElement(produto, campo)  # <nome>, <preco>, <quantidade>
        filho.text = linha[campo]  # .text define o conteúdo entre as tags


# ET.indent() percorre a árvore e adiciona quebras de linha e indentação.
# O XML resultante fica legível para humanos (requer Python 3.9 ou mais recente).
ET.indent(raiz, space="  ")

# ET.ElementTree encapsula a raiz para permitir salvar em arquivo.
# xml_declaration=True adiciona <?xml version='1.0' encoding='utf-8'?> automaticamente.
arvore = ET.ElementTree(raiz)
arvore.write("produtos_et.xml", encoding="utf-8", xml_declaration=True)

print("\nprodutos_et.xml gerado.")


# --- Por que ElementTree e não strings? ---

# O ganho mais importante é o escaping automático de caracteres especiais.
# Se um valor contiver <, >, & ou aspas, ElementTree os converte para entidades XML:
#   &  ->  &amp;
#   <  ->  &lt;
#   >  ->  &gt;
#
# Teste: crie um elemento com texto problemático e veja o que é salvo no arquivo.

teste = ET.Element("produtos")
p = ET.SubElement(teste, "produto")
nome = ET.SubElement(p, "nome")
nome.text = "Cabo & Adaptador <USB>"  # contém & e < — inválidos em XML puro

ET.indent(teste, space="  ")
ET.ElementTree(teste).write("teste_escaping.xml", encoding="utf-8", xml_declaration=True)

# Abra teste_escaping.xml e veja que o ElementTree escreveu:
#   <nome>Cabo &amp; Adaptador &lt;USB&gt;</nome>
# Um XML válido. Na abordagem manual, esse valor quebraria o arquivo.
print("teste_escaping.xml gerado — veja como & e < foram escapados.")
