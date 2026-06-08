# Aula 0

A primeira aula busca conscientizar sobre a sintaxe básica do Python.
Esta aula assume conhecimento básico prévio sobre linguagens de
programação.

## Z. Rodando um arquivo de Python

Para rodar um arquivo Python, navegue até o diretório (como `.../aula-0/`) e
execute o arquivo utilizando o comando:

```sh
python NOME_DO_ARQUIVO.py

# Ex.:
python a-hello-world.py
```

## A. Hello World

Começamos com o mais simples dos programas em Python, um "Hello World". Analise
o código encontrado em [a-hello-world.py](./a-hello-world.py).

- `print()` exibe uma mensagem no console.
- `input()` aguarda o usuário digitar algo e retorna o valor como string.

## B. Variáveis

Variáveis são criadas simplesmente atribuindo um valor — sem declaração de tipo.

O Python usa **tipagem dinâmica**: o tipo é inferido automaticamente.
A convenção de nomenclatura é **snake_case**.

Para misturar tipos em strings, use conversão explícita ou f-strings:

```python
idade = 30
print("Idade: " + str(idade))   # conversão explícita
print(f"Idade: {idade}")        # f-string (preferível)
```

Observe o exemplo em [b-variaveis-simples.py](./b-variaveis-simples.py).

## C. Variáveis Complexas

Estruturas de dados para armazenar múltiplos valores.

| Estrutura | Sintaxe         | Característica principal              |
|-----------|-----------------|---------------------------------------|
| `list`    | `[1, 2, 3]`     | Ordenada, indexada, aceita duplicatas |
| `dict`    | `{"a": 1}`      | Chave-valor, acesso direto pela chave |
| `set`     | `{1, 2, 3}`     | Sem duplicatas, verificação O(1)      |
| `class`   | `class Nome:`   | Agrupa dados e comportamento          |

Observe o exemplo em [c-variaveis-complexas.py](./c-variaveis-complexas.py).

## Proposta de Exercícios

1. Crie um programa no qual um usuário digita seu nome e idade e é mostrada
uma mensagem de "olá" com seu nome junto da sua idade daqui 10 anos.

2. Incremente no programa anterior para funcionar com três pessoas. Faça uso de listas.

- Não hesite de procurar na internet documentações e exemplos.
- Evite usar IA.
