# Aula 5

Esta aula cobre geração de XML a partir de um arquivo CSV em Python. Assume domínio do conteúdo das Aulas 0, 1, 2, 3 e 4.

## A. O formato CSV e como ler manualmente

CSV significa *Comma-Separated Values* — valores separados por vírgula. É um dos formatos mais simples e universais para guardar dados em tabela: listas de produtos, cadastros, exportações de planilha. Um arquivo CSV típico tem esta cara:

```
nome,preco,quantidade
Notebook,3500.00,10
Mouse,89.90,50
```

A **primeira linha** costuma ser o cabeçalho — os nomes das colunas. As demais são os dados. CSV é só um arquivo de texto comum — podemos abri-lo com `open()` e separar os campos com `.split(",")`:

```python
with open("produtos.csv", encoding="utf-8") as arquivo:
    linhas = arquivo.readlines()

cabecalho = linhas[0].strip().split(",")   # ['nome', 'preco', 'quantidade']
dados = linhas[1:]                          # fatia: tudo a partir do índice 1

for linha in dados:
    campos = linha.strip().split(",")
    print(campos)   # ['Notebook', '3500.00', '10'], etc.
```

`linhas[1:]` é uma fatia (*slice*) — seleciona tudo a partir do índice 1, pulando o cabeçalho. Passamos `encoding="utf-8"` no `open()` para garantir que acentos sejam lidos corretamente.

Uma função útil para o que vem a seguir: `zip()`. Ela emparelha dois iteráveis posição a posição:

```python
zip(["nome", "preco"], ["Notebook", "3500.00"])
# -> [("nome", "Notebook"), ("preco", "3500.00")]
```

Iterar com `for tag, valor in zip(cabecalho, campos)` nos dá ao mesmo tempo o nome da coluna e o valor — exatamente o que precisamos para construir tags XML dinamicamente.

Observe o exemplo em [a-ler-csv-manual.py](./a-ler-csv-manual.py). Use o arquivo [produtos.csv](./produtos.csv) incluído nesta pasta para testar.

## B. O formato XML e como gerá-lo como string

XML *(eXtensible Markup Language)* é uma linguagem de marcação com uma diferença fundamental em relação ao HTML: **você define os próprios nomes das tags**. Não há tags predefinidas — as tags descrevem os dados que carregam:

```xml
<?xml version="1.0" encoding="utf-8"?>
<produtos>
  <produto>
    <nome>Notebook</nome>
    <preco>3500.00</preco>
    <quantidade>10</quantidade>
  </produto>
</produtos>
```

Três regras que o XML exige e o HTML perdoa:

1. **Declaração XML**: o arquivo deve começar com `<?xml version="1.0" encoding="utf-8"?>`.
2. **Elemento raiz único**: todo o conteúdo deve estar dentro de um único elemento envolvente — aqui, `<produtos>`.
3. **Toda tag aberta deve ser fechada**: `<nome>Notebook</nome>`. Tags sem conteúdo podem ser autofechadas: `<vazio/>`.

Como XML é texto puro, geramos exatamente como textos comuns — concatenando strings:

```python
xml = "<?xml version='1.0' encoding='utf-8'?>"
xml += "<produtos>"
xml += "<produto>"
xml += "<nome>Notebook</nome>"
xml += "<preco>3500.00</preco>"
xml += "<quantidade>10</quantidade>"
xml += "</produto>"
xml += "</produtos>"

with open("produtos.xml", "w", encoding="utf-8") as arquivo:
    arquivo.write(xml)
```

Sem indentação — o XML fica compacto, tudo em uma linha, mas é completamente válido. Qualquer *parser* (programa que lê XML) processa normalmente.

Além de conteúdo entre tags, elementos podem ter **atributos** — dados extras dentro da tag de abertura:

```xml
<produto id="1" categoria="informatica">
  <nome>Notebook</nome>
</produto>
```

No Python, basta incluir na string: `"<produto id='1' categoria='informatica'>"`.

Observe o exemplo em [b-xml-manual.py](./b-xml-manual.py).

## C. CSV → XML: a solução manual completa

Com leitura de CSV (seção A) e geração de XML como string (seção B), temos tudo para o programa completo:

```python
with open("produtos.csv", encoding="utf-8") as arquivo:
    linhas = arquivo.readlines()

cabecalho = linhas[0].strip().split(",")
dados = linhas[1:]

xml = "<?xml version='1.0' encoding='utf-8'?>"
xml += "<produtos>"

for linha in dados:
    campos = linha.strip().split(",")
    xml += "<produto>"
    for tag, valor in zip(cabecalho, campos):
        xml += "<" + tag + ">" + valor + "</" + tag + ">"
    xml += "</produto>"

xml += "</produtos>"

with open("produtos.xml", "w", encoding="utf-8") as arquivo:
    arquivo.write(xml)
```

O ponto central: `zip(cabecalho, campos)` emparelha cada nome de coluna com o valor da linha correspondente. Com isso, as tags são construídas dinamicamente — sem precisar saber de antemão quais são as colunas. Se o CSV ganhar uma coluna amanhã, o programa já a inclui no XML automaticamente.

**Limitação importante**: e se um valor contiver `<`, `>` ou `&`? Por exemplo, `"Cabo USB & Adaptador <1m>"`. A concatenação geraria XML inválido — o *parser* recusaria o arquivo porque não consegue distinguir o `<` do valor de um `<` que abre uma tag. Na abordagem manual, seria preciso substituir esses caracteres manualmente. A seção D resolve isso.

Observe o exemplo em [c-csv-para-xml-manual.py](./c-csv-para-xml-manual.py).

## D. Os módulos `csv` e `xml.etree.ElementTree`

Python tem dois módulos da biblioteca padrão que resolvem os dois problemas da abordagem manual:

- `csv` — lida corretamente com vírgulas dentro de campos entre aspas
- `xml.etree.ElementTree` — garante XML válido, inclusive escapando caracteres especiais

Ambos são importados com `import`. O `as ET` é um **alias** — um apelido para evitar escrever o nome longo toda hora:

```python
import csv
import xml.etree.ElementTree as ET
```

### Lendo com `csv.DictReader`

`DictReader` transforma cada linha em um dicionário, acessível pelo nome da coluna:

```python
with open("produtos.csv", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    campos = leitor.fieldnames    # nomes das colunas: ['nome', 'preco', 'quantidade']
    dados = list(leitor)          # lista de dicionários: [{'nome': 'Notebook', ...}, ...]
```

### Gerando XML com `ElementTree`

`ElementTree` representa o XML como uma **árvore de objetos** em memória. Em vez de strings, criamos objetos que representam cada elemento e os encaixamos uns dentro dos outros:

```python
raiz = ET.Element("produtos")           # cria <produtos> — o elemento raiz

produto = ET.SubElement(raiz, "produto")    # cria <produto> como filho de <produtos>

filho = ET.SubElement(produto, "nome")      # cria <nome> como filho de <produto>
filho.text = "Notebook"                     # .text define o conteúdo: <nome>Notebook</nome>
```

### Solução completa

```python
import csv
import xml.etree.ElementTree as ET

with open("produtos.csv", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    campos = leitor.fieldnames
    dados = list(leitor)

raiz = ET.Element("produtos")

for linha in dados:
    produto = ET.SubElement(raiz, "produto")
    for campo in campos:
        filho = ET.SubElement(produto, campo)
        filho.text = linha[campo]

ET.indent(raiz, space="  ")   # adiciona indentação (Python 3.9+)

arvore = ET.ElementTree(raiz)
arvore.write("produtos.xml", encoding="utf-8", xml_declaration=True)
```

`ET.indent()` percorre a árvore e insere quebras de linha e espaços — o XML gerado fica legível para humanos, diferente do compacto da abordagem manual. `xml_declaration=True` adiciona a linha `<?xml ...?>` automaticamente.

### O ganho mais importante: escaping automático

Se um valor contiver `<`, `>` ou `&`, o `ElementTree` os converte para entidades XML sem nenhum código extra:

```python
filho.text = "Cabo & Adaptador <USB>"
# escrito no arquivo como: <nome>Cabo &amp; Adaptador &lt;USB&gt;</nome>
```

Na abordagem manual, esse valor quebraria o arquivo XML. Com `ElementTree`, é tratado corretamente.

Observe o exemplo em [d-modulo-csv-e-xml.py](./d-modulo-csv-e-xml.py).

## Proposta de Exercícios

1. Adicione um **atributo `indice`** ao elemento `<produto>`, indicando a posição do produto no arquivo (1, 2, 3...). Na abordagem com `ElementTree`, use `produto.set("indice", str(i))` antes de adicionar os filhos — pesquise `.set()` na documentação. Na abordagem manual, inclua o atributo diretamente na string de abertura da tag.

2. Crie um arquivo `notas.csv` com colunas `aluno` e `nota` (pelo menos cinco alunos com notas variadas). Gere um `notas.xml` onde cada elemento `<aluno>` tenha um atributo `situacao` com o valor `"aprovado"` (nota ≥ 7) ou `"reprovado"` (nota < 7). Use `float()` para converter a nota antes de comparar.

3. Generalize a solução da seção C em uma **função** `csv_para_xml(caminho_csv, caminho_xml, tag_raiz, tag_linha)` onde `tag_raiz` é o nome do elemento raiz e `tag_linha` é o nome de cada elemento filho. A função não deve depender de nomes de colunas fixos. Teste com `produtos.csv` usando `tag_raiz="produtos"` e `tag_linha="produto"`, e depois com um CSV diferente que você mesmo criar.

- Não hesite de procurar na internet documentações e exemplos.
- Evite usar IA.
