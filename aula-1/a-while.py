# while executa um bloco enquanto a condição for verdadeira.
# Cuidado: se a condição nunca se tornar False, o loop é infinito.

contador = 0

while contador < 5:
    print(contador)
    contador += 1   # sem isso, loop infinito

# Resultado: 0 1 2 3 4

# "break" encerra o loop imediatamente, independente da condição.
# "continue" pula para a próxima iteração.

while True:
    entrada = input("Digite 'sair' para encerrar: ")
    if entrada == "sair":
        break
    print("Você digitou:", entrada)
