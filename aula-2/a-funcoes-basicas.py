# Funções evitam repetir código e organizam o programa em partes com responsabilidades claras.
# Uma função é definida com "def" e só roda quando chamada.

# Definição — o bloco indentado é o corpo da função.
def saudacao():
    print("Olá!")

# Chamada — o código dentro da função é executado agora.
saudacao()
saudacao()   # pode chamar quantas vezes quiser

# Sem a chamada, a função não faz nada.
# Definir não é o mesmo que executar.


# Exemplo prático: sem função, há repetição.
# (Imagine precisar mudar o texto em dez lugares.)

print("----")
print("Bem-vindo!")
print("----")

print("----")
print("Até logo!")
print("----")


# Com função, a lógica fica em um único lugar.

def separador():
    print("----")

separador()
print("Bem-vindo!")
separador()

separador()
print("Até logo!")
separador()
