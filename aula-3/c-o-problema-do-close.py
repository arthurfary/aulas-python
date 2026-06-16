# Até agora, todo arquivo aberto com open() precisou ser fechado manualmente
# com .close(). Isso é fácil de esquecer — e tem um problema mais sério:

def ler_arquivo_com_erro():
    arquivo = open("alunos.txt")
    linhas = arquivo.readlines()
    numero = int(linhas[100])   # essa linha não existe -> gera um erro (IndexError)
    arquivo.close()             # essa linha NUNCA é executada, pois o erro interrompe a função antes
    return numero

# Se chamássemos ler_arquivo_com_erro() agora, o programa pararia com um erro
# e o arquivo "alunos.txt" ficaria aberto, sem que close() fosse chamado.
# Em um programa pequeno isso quase não importa. Em um programa grande,
# que abre e fecha muitos arquivos, isso pode causar arquivos corrompidos
# ou o sistema reclamando que "o arquivo já está em uso".


# Uma solução parcial é usar try/finally: o bloco "finally" sempre executa,
# mesmo que ocorra um erro no meio do caminho.

def ler_arquivo_com_finally():
    arquivo = open("alunos.txt")
    try:
        linhas = arquivo.readlines()
        print(linhas[0])
    finally:
        arquivo.close()   # executa sempre, com ou sem erro

ler_arquivo_com_finally()

# Isso funciona, mas exige lembrar de usar try/finally toda vez — ainda é
# fácil esquecer, e o código fica mais verboso.


# Python oferece uma forma melhor para resolver exatamente esse problema:
# a instrução "with". Ela abre o arquivo, executa o bloco indentado, e
# GARANTE que o arquivo será fechado ao final — mesmo que ocorra um erro.

with open("alunos.txt") as arquivo:
    linhas = arquivo.readlines()
    print(linhas[0])

# Não há .close() explícito aqui — o "with" cuida disso automaticamente
# quando o bloco indentado termina (ou quando um erro o interrompe).

# A partir de agora, "with" é a forma recomendada de trabalhar com arquivos.
# As próximas seções usam apenas esse formato.
