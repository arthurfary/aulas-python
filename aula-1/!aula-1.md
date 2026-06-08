# Aula 1

Esta aula cobre estruturas de repetição (loops). Assume domínio do conteúdo da Aula 0.

## A. while

O `while` repete um bloco enquanto a condição for `True`.

```python
while condicao:
    # bloco
```

- `break` encerra o loop imediatamente.
- `continue` pula para a próxima iteração.

Observe o exemplo em [a-while.py](./a-while.py).

## B. for com range()

`range()` gera uma sequência de números. Útil quando o número de iterações é conhecido.

```python
range(stop)              # 0 até stop-1
range(start, stop)       # start até stop-1
range(start, stop, step) # com passo customizado
```

Observe o exemplo em [b-for-range.py](./b-for-range.py).

## C. for sobre listas

O `for` pode iterar diretamente pelos elementos de qualquer sequência.

```python
for aluno in alunos:
    print(aluno)
```

Quando precisar do índice, use `enumerate()`:

```python
for i, aluno in enumerate(alunos):
    print(i, aluno)
```

Observe o exemplo em [c-for-lista.py](./c-for-lista.py).

## D. Padrões comuns

`zip()` une duas listas em pares, evitando o acesso por índice.

**List comprehension** cria uma lista em uma linha:

```python
quadrados = [x ** 2 for x in range(6)]
```

Observe o exemplo em [d-loops-complexos.py](./d-loops-complexos.py).

## Proposta de Exercícios

1. Escreva um programa que imprime os números de 1 a 100, mas substitui múltiplos de 3 por "Fizz", múltiplos de 5 por "Buzz" e múltiplos de ambos por "FizzBuzz".

2. Dado uma lista de nomes, peça ao usuário um nome e informe em que posição da lista ele está (ou que não foi encontrado).

3. Use list comprehension para criar uma lista com apenas os nomes da lista anterior que tenham mais de 4 letras.

- Não hesite de procurar na internet documentações e exemplos.
- Evite usar IA.
