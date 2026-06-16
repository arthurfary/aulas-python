# Com "with", a sintaxe muda pouco — só não precisamos mais chamar .close().
# A estrutura é: with open(caminho, modo) as variavel:

with open("alunos.txt") as arquivo:
    for linha in arquivo:
        print(linha.strip())

# Fora do bloco indentado, o arquivo já está fechado automaticamente.


# Escrita com "with" funciona da mesma forma, usando os modos já conhecidos.

with open("saida.txt", "w") as arquivo:
    arquivo.write("Linha escrita com with\n")
    arquivo.write("Muito mais seguro\n")

with open("saida.txt", "a") as arquivo:
    arquivo.write("Linha adicionada depois, ainda com with\n")

with open("saida.txt") as arquivo:
    print(arquivo.read())


# É possível abrir mais de um arquivo no mesmo "with", separando por vírgula.
# Útil, por exemplo, para ler de um arquivo e escrever em outro ao mesmo tempo.

with open("alunos.txt") as entrada, open("maiores.txt", "w") as saida:
    for linha in entrada:
        nome, idade = linha.strip().split(",")
        if int(idade) >= 18:
            saida.write(nome + "\n")

with open("maiores.txt") as arquivo:
    print("Maiores de idade:")
    print(arquivo.read())


# Reescrevendo o exemplo de cadastro (arquivo b) usando with e funções,
# juntando tudo que foi visto até aqui:


def cadastrar_pessoa():
    nome = input("Nome: ")
    idade = input("Idade: ")
    return nome, idade


def salvar_cadastros(pessoas, caminho):
    with open(caminho, "w") as arquivo:
        for nome, idade in pessoas:
            arquivo.write(nome + "," + idade + "\n")


pessoas = []
for _ in range(3):
    pessoas.append(cadastrar_pessoa())

salvar_cadastros(pessoas, "cadastro.txt")

print("Cadastro salvo em cadastro.txt")
