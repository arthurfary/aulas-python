# Loops aninhados e padrões comuns.

# Loop aninhado: o loop interno roda completo para cada iteração do externo.

alunos = ["Jonas", "Maria", "Pedro"]
notas = [7, 9, 5]

for i in range(len(alunos)):
    print(alunos[i], "→", notas[i])

# Uma forma mais pythônica de fazer o mesmo com zip().
# zip() une duas listas em pares.

for aluno, nota in zip(alunos, notas):
    print(aluno, "→", nota)


# List comprehension: cria uma lista nova a partir de um loop em uma linha.
# Formato: [expressao for item in iteravel]

quadrados = [x ** 2 for x in range(6)]
print(quadrados)   # [0, 1, 4, 9, 16, 25]

# Com condição (filtrando apenas pares):
pares = [x for x in range(10) if x % 2 == 0]
print(pares)   # [0, 2, 4, 6, 8]
