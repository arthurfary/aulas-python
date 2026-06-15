# "return" encerra a função e devolve um valor para quem a chamou.
# Sem return, a função devolve None automaticamente.

def somar(a, b):
    return a + b

resultado = somar(3, 4)
print(resultado)   # 7

# O valor retornado pode ser usado diretamente em expressões.
print(somar(10, 20) * 2)   # 60


# return também pode ser usado para encerrar a função mais cedo.

def dividir(a, b):
    if b == 0:
        print("Erro: divisão por zero.")
        return          # encerra sem devolver valor (retorna None)
    return a / b

print(dividir(10, 2))   # 5.0
print(dividir(10, 0))   # imprime o erro e retorna None


# Funções sem return útil: servem apenas para executar ações (como print).
# Por convenção, o retorno implícito é None.

def exibir_dobro(numero):
    print(numero * 2)

valor = exibir_dobro(5)   # imprime 10
print(valor)              # None — não havia return


# Exemplo prático: revisitando o cálculo de idade da Aula 0.
# Antes, a lógica estava misturada com o input/print.
# Agora, calcular e exibir são responsabilidades separadas.

def idade_daqui_dez_anos(idade_atual):
    return idade_atual + 10

nome = input("Nome: ")
idade = int(input("Idade: "))

futura = idade_daqui_dez_anos(idade)
print(f"{nome} terá {futura} anos daqui a 10 anos.")
