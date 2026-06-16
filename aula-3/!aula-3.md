# Aula 3

Esta aula cobre manipulação de arquivos em Python. Assume domínio do conteúdo das Aulas 0, 1 e 2.

## A. Abrindo e lendo arquivos

`open()` abre um arquivo e devolve um objeto que representa esse arquivo, permitindo ler ou
escrever nele. Por padrão, `open()` abre o arquivo em modo de **leitura**.

Um padrão bastante comum (inclusive em outras linguagens) é abrir o arquivo e ir puxando
a **próxima linha** repetidamente, guardando-a em uma variável a cada volta de um loop, até
não haver mais linhas para ler:

```python
arquivo = open("alunos.txt")

linha = arquivo.readline()
while linha != "":
    print(linha.strip())
    linha = arquivo.readline()   # pega a próxima linha, sobrescrevendo a variável

arquivo.close()
```

`.readline()` lê **uma linha** por vez e avança a posição de leitura do arquivo — chamá-lo de
novo devolve a linha seguinte, e assim por diante. Quando não há mais linhas, `.readline()`
devolve uma **string vazia** (`""`), o que usamos como condição para parar o `while`.

Esse padrão é útil quando se quer processar uma linha por vez sem carregar o arquivo inteiro
na memória de uma só vez — importante em arquivos muito grandes.

Python, no entanto, oferece formas mais diretas de fazer a mesma coisa:

- `.read()` lê **todo** o conteúdo do arquivo de uma vez, como uma única string.
- `.readlines()` lê **todas as linhas** de uma vez e devolve uma lista de strings.
- Iterar sobre o arquivo diretamente com `for` — a forma mais comum no dia a dia em Python:

```python
arquivo = open("alunos.txt")
for linha in arquivo:
    print(linha.strip())
arquivo.close()
```

Em todos os casos, depois de usar o arquivo é preciso **fechá-lo** com `.close()` — isso
libera o arquivo para outros programas (ou o sistema) usarem.

Cada linha do arquivo já contém uma quebra de linha (`\n`) no final. Por isso usamos
`.strip()`, que remove espaços e quebras de linha das pontas de uma string — sem ele,
`print()` adicionaria uma quebra extra, deixando linhas em branco entre cada saída.

Observe o exemplo em [a-abrir-e-ler.py](./a-abrir-e-ler.py). Use o arquivo
[alunos.txt](./alunos.txt) incluído nesta pasta para testar.

## B. Escrevendo e adicionando conteúdo

`open()` aceita um segundo argumento: o **modo** de abertura. Os mais usados são:

| Modo | Nome      | Comportamento                                                        |
|------|-----------|-----------------------------------------------------------------------|
| `r`  | leitura   | Padrão. Dá erro se o arquivo não existir.                            |
| `w`  | escrita   | **Apaga** o conteúdo existente. Cria o arquivo se ele não existir.   |
| `a`  | append    | Escreve no **final**, sem apagar. Cria o arquivo se ele não existir. |

```python
arquivo = open("saida.txt", "w")
arquivo.write("Primeira linha\n")
arquivo.close()

arquivo = open("saida.txt", "a")
arquivo.write("Segunda linha, adicionada depois\n")
arquivo.close()
```

Diferente do `print()`, `.write()` **não** adiciona `\n` automaticamente — é preciso incluir
manualmente quando se quer quebrar a linha.

> Existem outros modos menos comuns, como `r+` (leitura e escrita sem apagar o conteúdo) e
> `x` (cria o arquivo, mas dá erro se ele já existir). Vale saber que existem, mas não são o
> foco desta aula.

Observe o exemplo em [b-escrever-e-adicionar.py](./b-escrever-e-adicionar.py).

## C. O problema de fechar manualmente

Toda vez que um arquivo é aberto com `open()`, é responsabilidade de quem escreveu o código
lembrar de chamar `.close()`. O problema é que isso é fácil de esquecer — e, pior, se ocorrer
um erro **antes** do `.close()`, ele nunca chega a ser executado, e o arquivo permanece aberto:

```python
def ler_arquivo_com_erro():
    arquivo = open("alunos.txt")
    linhas = arquivo.readlines()
    numero = int(linhas[100])   # gera um erro -> a função para aqui
    arquivo.close()             # nunca é executado
    return numero
```

Uma solução parcial é o `try/finally`, visto que o bloco `finally` sempre executa, mesmo
quando ocorre um erro:

```python
arquivo = open("alunos.txt")
try:
    linhas = arquivo.readlines()
    print(linhas[0])
finally:
    arquivo.close()
```

Funciona, mas ainda exige lembrar de usá-lo toda vez, e deixa o código mais verboso.

Observe o exemplo em [c-o-problema-do-close.py](./c-o-problema-do-close.py).

## D. A instrução `with`

Python oferece uma forma melhor de resolver esse problema: `with`. Ela abre o arquivo,
executa o bloco indentado e **garante** que o arquivo será fechado ao final — mesmo que
ocorra um erro no meio do caminho.

```python
with open("alunos.txt") as arquivo:
    for linha in arquivo:
        print(linha.strip())
```

Não há `.close()` explícito — o `with` cuida disso automaticamente quando o bloco termina.
A partir de agora, `with` é a forma recomendada de trabalhar com arquivos, e funciona com
qualquer modo já visto (`r`, `w`, `a`):

```python
with open("saida.txt", "w") as arquivo:
    arquivo.write("Linha escrita com with\n")

with open("saida.txt", "a") as arquivo:
    arquivo.write("Linha adicionada depois\n")
```

É possível até abrir mais de um arquivo no mesmo `with`, separando por vírgula — útil para
ler de um arquivo e escrever em outro ao mesmo tempo:

```python
with open("alunos.txt") as entrada, open("maiores.txt", "w") as saida:
    for linha in entrada:
        nome, idade = linha.strip().split(",")
        if int(idade) >= 18:
            saida.write(nome + "\n")
```

Observe o exemplo em [d-with.py](./d-with.py), que também combina `with` com funções,
juntando tudo que foi visto nesta e nas aulas anteriores.

## Proposta de Exercícios

1. Escreva uma função `contar_linhas` que recebe um argumento: o caminho de um arquivo de
   texto. A função deve abrir o arquivo usando `with`, percorrer suas linhas e **retornar**
   a quantidade total de linhas encontradas. Teste-a com o arquivo `alunos.txt` desta pasta
   e exiba o resultado.

2. Usando o arquivo `alunos.txt` (cada linha no formato `nome,idade`), escreva um programa
   que leia todas as linhas, separe nome e idade de cada uma (lembre-se de `.split(",")`,
   visto na Aula 1), e escreva em um novo arquivo `adultos.txt` apenas os nomes das pessoas
   com 18 anos ou mais — um nome por linha. Use `with` tanto para ler `alunos.txt` quanto
   para escrever `adultos.txt`.

3. Escreva um pequeno sistema de anotações por linha de comando. Crie uma função
   `adicionar_nota` que recebe uma string com o texto da nota e a adiciona ao final do
   arquivo `notas.txt` (sem apagar notas anteriores). Crie também uma função `listar_notas`
   que abre `notas.txt`, exibe cada nota numerada (1, 2, 3...) e, se o arquivo ainda não
   existir, avisa que não há notas salvas em vez de gerar um erro — pesquise sobre o
   bloco `try/except` para tratar esse caso. No programa principal, monte um loop que
   pergunte ao usuário se deseja adicionar uma nota ou listar todas, chamando a função
   correspondente, até que ele decida sair.

- Não hesite de procurar na internet documentações e exemplos.
- Evite usar IA.
