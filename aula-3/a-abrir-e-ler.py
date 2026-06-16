# Para trabalhar com arquivos, primeiro é preciso abri-los com open().
# open() recebe o caminho do arquivo e devolve um objeto que representa esse arquivo.
# Por padrão, open() abre o arquivo em modo de LEITURA ("r" — read).

arquivo = open("alunos.txt")

# .readline() lê UMA linha por vez e avança a posição de leitura.
# Chamando .readline() de novo, a próxima linha é devolvida — e assim por diante.
# Quando não há mais linhas, .readline() devolve uma string vazia "".

linha = arquivo.readline()
while linha != "":
    print(linha.strip())
    linha = arquivo.readline()   # pega a próxima linha, sobrescrevendo a variável

arquivo.close()

# Esse é o padrão "puxar a próxima linha em loop até acabar" — útil quando
# se quer processar uma linha por vez, sem carregar o arquivo inteiro de uma vez
# na memória (importante para arquivos muito grandes).


# Agora vamos ver outras formas de ler, todas fazendo, no fundo, a mesma coisa.

arquivo = open("alunos.txt")

# .read() lê todo o conteúdo do arquivo de uma vez, como uma única string.

conteudo = arquivo.read()
print(conteudo)

# Depois de terminar de usar o arquivo, é preciso FECHÁ-LO com .close().
# Isso libera o arquivo para outros programas (ou o próprio sistema) usarem.

arquivo.close()


# Se você esquecer de fechar, o programa ainda funciona, mas o arquivo
# fica "preso" — em programas grandes isso pode causar travamentos ou
# perda de dados, especialmente quando se está escrevendo.


# Outras formas de ler:

arquivo = open("alunos.txt")

# .readlines() lê todas as linhas e devolve uma lista de strings.
linhas = arquivo.readlines()
print(linhas)

arquivo.close()


# O mais comum, no entanto, é simplesmente iterar sobre o arquivo
# diretamente com um for — cada volta do loop devolve uma linha.

arquivo = open("alunos.txt")

for linha in arquivo:
    print(linha)

arquivo.close()

# Você deve ter notado linhas em branco extras no resultado acima.
# Isso acontece porque cada linha do arquivo já vem com um "\n" no final,
# e o print() adiciona outro. .strip() remove espaços e quebras de linha
# das pontas de uma string, resolvendo o problema:

arquivo = open("alunos.txt")

for linha in arquivo:
    print(linha.strip())

arquivo.close()
