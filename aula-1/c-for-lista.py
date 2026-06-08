# for sobre uma lista itera diretamente pelos elementos, sem precisar de índice.

alunos = ["Jonas", "Maria", "Pedro"]

for aluno in alunos:
    print("Olá,", aluno)

# Quando precisar do índice junto com o elemento, use enumerate().
# enumerate() retorna pares (índice, elemento) a cada iteração.

for i, aluno in enumerate(alunos):
    print(i, aluno)   # 0 Jonas / 1 Maria / 2 Pedro

# for também funciona em strings — itera letra por letra.
for letra in "Python":
    print(letra)
