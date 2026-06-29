# Aula 5

Esta aula cobre geração de HTML a partir de um arquivo CSV em Python. Assume domínio do conteúdo das Aulas 0, 1, 2, 3 e 4.

## A. O formato CSV e como ler manualmente

CSV significa *Comma-Separated Values* — valores separados por vírgula. É um dos formatos mais simples e universais para guardar dados em tabela: listas de produtos, cadastros de alunos, exportações de planilha. Praticamente todo programa que lida com dados consegue ler e escrever CSV.

Um arquivo CSV típico tem esta cara:

```
nome,preco,quantidade
Notebook,3500.00,10
Mouse,89.90,50
```

A **primeira linha** costuma ser o cabeçalho — os nomes das colunas. As demais são os dados. Cada coluna é separada por vírgula, cada linha é uma entrada.

CSV é só um arquivo de texto comum. Já sabemos abrir e ler arquivos (Aula 3) — podemos ler linha a linha e separar os campos com `.split(",")`:

```python
with open("produtos.csv", encoding="utf-8") as arquivo:
    linhas = arquivo.readlines()

cabecalho = linhas[0].strip().split(",")
print(cabecalho)   # ['nome', 'preco', 'quantidade']

dados = linhas[1:]   # fatia que pega do segundo elemento em diante

for linha in dados:
    campos = linha.strip().split(",")
    print(campos)   # ['Notebook', '3500.00', '10'], etc.
```

`linhas[1:]` é uma fatia (*slice*) — já vista na Aula 1 — que seleciona tudo a partir do índice 1, pulando a linha 0, que é o cabeçalho.

Passamos `encoding="utf-8"` no `open()` para garantir que acentos e caracteres especiais sejam lidos corretamente. Boa prática adotar isso em todos os arquivos de texto.

Observe o exemplo em [a-ler-csv-manual.py](./a-ler-csv-manual.py). Use o arquivo [produtos.csv](./produtos.csv) incluído nesta pasta para testar.

## B. Escrevendo HTML como string

HTML é uma linguagem de marcação — arquivos `.html` são só texto com **tags** que dizem ao navegador como exibir o conteúdo. E como é texto, podemos gerá-lo com o `.write()` já conhecido.

A abordagem mais direta: construir uma string e concatenar as tags uma a uma. Não usamos indentação no HTML que geramos — o navegador ignora isso, e sem indentação o código Python fica mais simples:

```python
html = "<html>"
html += "<head><meta charset='utf-8'><title>Produtos</title></head>"
html += "<body>"
html += "<h1>Lista de Produtos</h1>"
html += "</body>"
html += "</html>"

with open("saida.html", "w", encoding="utf-8") as arquivo:
    arquivo.write(html)
```

Ao abrir `saida.html` no navegador, o título aparece na aba e o `<h1>` é exibido em destaque — mesmo o HTML estando tudo em uma linha, sem espaços.

Para exibir dados em tabela, usamos estas tags:

| Tag | Função |
|-----|--------|
| `<table>` | Define a tabela inteira |
| `<tr>` | *Table row* — uma linha da tabela |
| `<th>` | *Table header* — célula de cabeçalho (negrito por padrão) |
| `<td>` | *Table data* — célula de dado comum |

O atributo `border='1'` na `<table>` faz aparecer as bordas. Sem ele, a tabela existe mas fica invisível.

```python
html = "<html>"
html += "<head><meta charset='utf-8'><title>Produtos</title></head>"
html += "<body>"
html += "<table border='1'>"

html += "<tr>"
html += "<th>Nome</th><th>Preço</th>"
html += "</tr>"

html += "<tr>"
html += "<td>Notebook</td><td>3500.00</td>"
html += "</tr>"

html += "</table>"
html += "</body>"
html += "</html>"
```

Cada produto virou um `<tr>` com seus campos dentro de `<td>`. Funciona — mas estamos escrevendo os dados na mão. A próxima seção automatiza isso lendo o CSV.

Observe o exemplo em [b-html-manual.py](./b-html-manual.py).

## C. CSV → HTML: a solução manual completa

Com o que vimos nas seções A e B, já temos tudo para montar o programa completo. A ideia central é percorrer o CSV com um `for` e, a cada linha, adicionar um `<tr>` no HTML:

```python
with open("produtos.csv", encoding="utf-8") as arquivo:
    linhas = arquivo.readlines()

cabecalho = linhas[0].strip().split(",")
dados = linhas[1:]

html = "<html>"
html += "<head><meta charset='utf-8'><title>Produtos</title></head>"
html += "<body>"
html += "<h1>Lista de Produtos</h1>"
html += "<table border='1'>"

# Cabeçalho da tabela: percorre os nomes das colunas e gera um <th> para cada
html += "<tr>"
for campo in cabecalho:
    html += "<th>" + campo + "</th>"
html += "</tr>"

# Dados: cada linha do CSV vira um <tr>, cada campo dentro dela vira um <td>
for linha in dados:
    campos = linha.strip().split(",")
    html += "<tr>"
    for campo in campos:
        html += "<td>" + campo + "</td>"
    html += "</tr>"

html += "</table>"
html += "</body>"
html += "</html>"

with open("produtos.html", "w", encoding="utf-8") as arquivo:
    arquivo.write(html)
```

O ponto mais importante aqui é que o loop do cabeçalho gera os `<th>` **dinamicamente** — sem saber de antemão quantas colunas existem. Se o CSV ganhar uma coluna amanhã, o programa já a inclui na tabela automaticamente. A mesma lógica vale para as linhas de dados.

Observe o exemplo em [c-csv-para-html-manual.py](./c-csv-para-html-manual.py).

## D. O módulo `csv`

A abordagem manual com `.split(",")` tem uma limitação: e se um campo contiver vírgula?

```
nome,cidade
João,São Paulo
Maria,"Rio de Janeiro, RJ"
```

O `.split(",")` quebraria `"Rio de Janeiro, RJ"` em dois campos — `"Rio de Janeiro"` e `" RJ"` — o que é errado. O formato CSV define que campos com vírgula devem ser envolvidos por aspas, mas implementar essa lógica na mão seria trabalhoso.

Python tem um módulo chamado `csv` que resolve isso. Módulos são conjuntos de código prontos que acompanham o Python — a chamada **biblioteca padrão**. Para usar um módulo, usamos `import` no topo do arquivo:

```python
import csv
```

A partir daí, `csv.` dá acesso a tudo que o módulo oferece.

### `csv.reader`

`csv.reader` lê o arquivo linha a linha, já separando os campos e tratando as aspas corretamente:

```python
import csv

with open("produtos.csv", encoding="utf-8") as arquivo:
    leitor = csv.reader(arquivo)
    cabecalho = next(leitor)   # avança uma posição e retorna a primeira linha
    for linha in leitor:       # a partir daqui, só os dados
        print(linha)
```

`next()` é uma função built-in que avança um iterador uma posição e retorna o que estava lá. Depois de chamar `next(leitor)`, o `for` começa da linha seguinte — os dados, sem o cabeçalho.

### `csv.DictReader`

Uma variação mais prática é o `csv.DictReader`. Ele usa o cabeçalho como chave e transforma cada linha em um dicionário:

```python
import csv

with open("produtos.csv", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        print(linha["nome"], "->", linha["preco"])
```

Em vez de `linha[0]` e `linha[1]`, usamos `linha["nome"]` e `linha["preco"]` — muito mais legível quando o CSV tem muitas colunas. O `DictReader` já pula o cabeçalho automaticamente.

### Solução completa com `DictReader`

```python
import csv

with open("produtos.csv", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    campos = leitor.fieldnames    # lista dos nomes das colunas
    dados = list(leitor)          # converte o restante do iterador para lista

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
        html += "<td>" + linha[campo] + "</td>"
    html += "</tr>"

html += "</table>"
html += "</body>"
html += "</html>"

with open("produtos.html", "w", encoding="utf-8") as arquivo:
    arquivo.write(html)
```

A estrutura do HTML é idêntica à da seção C. A diferença está na leitura: `leitor.fieldnames` devolve a lista de colunas e `linha[campo]` acessa cada campo pelo nome — mais robusto e mais legível que índices numéricos.

Observe o exemplo em [d-modulo-csv.py](./d-modulo-csv.py).

## Proposta de Exercícios

1. Adicione um **rodapé de totais** ao HTML gerado. Depois de fechar o `</tbody>`, adicione um `<tfoot>` com uma linha de totais: a soma da coluna `quantidade` e a soma do valor total em estoque (que é `preco * quantidade` para cada produto — lembre-se de converter as strings para `float` e `int` antes de multiplicar). Pesquise as tags `<tfoot>` e `<b>` para destacar os valores.

2. Crie um arquivo `notas.csv` com colunas `aluno` e `nota` (insira pelo menos cinco alunos com notas variadas). Gere um `notas.html` onde a célula da nota seja **colorida**: verde (`style="background:lightgreen"`) para nota ≥ 7, vermelho (`style="background:tomato"`) para nota < 7. A cor vai como atributo na tag `<td>`, por exemplo: `<td style="background:lightgreen">8.5</td>`. Use um `if` para escolher a cor antes de montar a string da célula.

3. Generalize a solução da seção C em uma **função** `csv_para_html(caminho_csv, caminho_html, titulo)` que receba o caminho do CSV de entrada, o caminho do HTML de saída e um título para a página. A função não deve depender de nomes de colunas fixos — deve funcionar com qualquer CSV. Teste chamando-a com `produtos.csv` e com um CSV diferente que você mesmo crie.

- Não hesite de procurar na internet documentações e exemplos.
- Evite usar IA.
