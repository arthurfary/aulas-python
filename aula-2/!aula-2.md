# Aula 2

Esta aula cobre funções em Python. Assume domínio do conteúdo das Aulas 0 e 1.

## A. O que é uma função

Uma função é um bloco de código com nome que pode ser chamado (executado) quantas vezes quiser.
Ela resolve dois problemas: **evitar repetição** e **organizar o código em partes com responsabilidades claras**.

```python
def saudacao():
    print("Olá!")

saudacao()   # chama a função
saudacao()   # chama de novo — o bloco roda novamente
```

- `def` inicia a definição da função.
- O nome segue a mesma convenção das variáveis: **snake_case**.
- O bloco indentado é o **corpo** da função.

Observe o exemplo em [a-funcoes-basicas.py](./a-funcoes-basicas.py).

## B. Argumentos

Argumentos são valores passados para a função no momento da chamada.
Dentro da função eles se comportam como variáveis locais.

```python
def saudacao(nome):
    print("Olá,", nome)

saudacao("Maria")   # passa o valor "Maria" para o argumento `nome`
```

Uma função pode ter quantos argumentos quiser, separados por vírgula.
Também é possível definir **valores padrão** — o argumento se torna opcional:

```python
def saudacao(nome, cumprimento="Olá"):
    print(cumprimento + ",", nome)

saudacao("Maria")              # usa o padrão → "Olá, Maria"
saudacao("Pedro", "Oi")        # sobrescreve o padrão → "Oi, Pedro"
```

Observe o exemplo em [b-argumentos.py](./b-argumentos.py).

## C. Retorno

`return` encerra a função e devolve um valor para quem a chamou.
Sem `return`, a função devolve `None` automaticamente.

```python
def somar(a, b):
    return a + b

resultado = somar(3, 4)
print(resultado)   # 7
```

O valor retornado pode ser armazenado em uma variável, passado para outra função ou usado diretamente em uma expressão.

Observe o exemplo em [c-retorno.py](./c-retorno.py).

## D. Tipagem explícita (type hints)

Python aceita **anotações de tipo** em argumentos e retorno. Elas são **opcionais** — o código funciona sem elas — mas tornam a intenção clara e ajudam ferramentas como editores e linters a detectar erros.

```python
def somar(a: int, b: int) -> int:
    return a + b
```

| Parte              | Sintaxe           | O que indica                 |
|--------------------|-------------------|------------------------------|
| Tipo do argumento  | `nome: str`       | `nome` deve ser uma string   |
| Tipo do retorno    | `-> int`          | a função devolve um inteiro  |
| Sem retorno útil   | `-> None`         | a função não devolve nada    |

Tipos comuns: `int`, `float`, `str`, `bool`, `list`, `dict`.

> **Importante:** Python não impede que você passe o tipo errado — as anotações são apenas documentação e suporte para ferramentas externas.

Observe o exemplo em [d-tipagem.py](./d-tipagem.py).

## Proposta de Exercícios

### Em aula

1. Escreva uma função `calcular_media` que recebe um argumento: uma lista de números
   representando as notas de um aluno. A função deve calcular e **retornar** a média dessas notas.
   Lembre-se: para calcular a média, some todos os valores e divida pelo total de elementos —
   `len()` retorna o tamanho de uma lista. Fora da função, crie duas listas de notas (uma para
   cada aluno) e chame `calcular_media` para cada uma, imprimindo o resultado.

2. Escreva uma função `classificar_nota` que recebe um argumento: um número representando
   uma nota. A função deve analisar esse número e **retornar** uma string: `"aprovado"` se a nota
   for maior ou igual a 7, `"recuperação"` se for maior ou igual a 5, ou `"reprovado"` nos
   demais casos. Depois, use as duas funções em conjunto: para cada aluno do exercício anterior,
   calcule a média com `calcular_media` e passe o resultado para `classificar_nota`, exibindo
   o nome do aluno, sua média e sua situação.

3. Relembre o exercício FizzBuzz da Aula 1. Desta vez, escreva uma função `fizzbuzz` que
   recebe um argumento: um número inteiro `n`. A função deve **retornar** uma string —
   `"FizzBuzz"` se `n` for divisível por 3 e por 5 ao mesmo tempo, `"Fizz"` se for divisível
   apenas por 3, `"Buzz"` se for divisível apenas por 5, ou o próprio número convertido em
   string caso não se encaixe em nenhuma das condições anteriores. Fora da função, use um
   `for` com `range` para percorrer os números de 1 a 100, chame `fizzbuzz` a cada iteração
   e imprima o que ela retornar. Nenhuma lógica de divisibilidade deve aparecer fora da função.

### Tarefa

1. Escreva uma função `cumprimentar` que recebe dois argumentos: `nome`, uma string com o
   nome da pessoa, e `idioma`, uma string com o código do idioma desejado — esse segundo
   argumento deve ter `"pt"` como valor padrão, tornando-o opcional. A função deve **retornar**
   uma string com a saudação completa, por exemplo `"Olá, Maria!"`. Suporte pelo menos
   português (`"pt"`), inglês (`"en"`) e espanhol (`"es"`). Use um `dict` para associar cada
   código de idioma à saudação correspondente — assim o `if` fica fora da lógica principal.
   Fora da função, chame-a algumas vezes variando nome e idioma para testar todos os casos,
   inclusive o padrão.

2. Relembre o exercício 2 da Aula 0, em que três pessoas digitavam nome e idade. Reescreva-o
   usando uma função `cadastrar_pessoa` que não recebe argumentos. Dentro dela, use `input`
   para pedir o nome e a idade, e **retorne** um dicionário com as chaves `"nome"` e `"idade"`
   preenchidas. Fora da função, crie uma lista vazia e use um `for` com `range` para chamar
   `cadastrar_pessoa` três vezes, adicionando cada dicionário retornado à lista com `append`.
   Ao final, percorra a lista e exiba uma mensagem de boas-vindas para cada pessoa cadastrada.

3. Escreva uma função `contar_vogais` que recebe um argumento: uma string com qualquer texto.
   A função deve percorrer o texto caractere por caractere e contar quantas vogais encontrar
   (`a`, `e`, `i`, `o`, `u` — considere só minúsculas por enquanto), retornando esse total como
   inteiro. Lembre-se de que um `for` pode iterar sobre uma string letra por letra, como visto
   na Aula 1. Fora da função, crie uma lista com pelo menos cinco palavras e use um `for` para
   chamar `contar_vogais` em cada uma, exibindo a palavra e a quantidade de vogais encontradas.

4. Escreva uma função `inverter_lista` que recebe um argumento: uma lista com qualquer conteúdo.
   A função deve **retornar uma lista nova** com os elementos na ordem inversa — do último para
   o primeiro. A restrição é não usar `.reverse()` nem `[::-1]`: construa a lista nova
   manualmente dentro de um loop. Pense em como percorrer os índices da lista original de trás
   para frente usando `range` com os três argumentos. Fora da função, teste-a com pelo menos
   duas listas diferentes e imprima a original e a invertida lado a lado para confirmar o resultado.

- Não hesite de procurar na internet documentações e exemplos.
- Evite usar IA.
