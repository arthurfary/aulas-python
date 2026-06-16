# Para escrever em um arquivo, abrimos com o modo "w" (write).
# open(caminho, modo) — o segundo argumento define o que você pode fazer com o arquivo.

arquivo = open("saida.txt", "w")
arquivo.write("Primeira linha\n")
arquivo.write("Segunda linha\n")
arquivo.close()

# Atenção: o modo "w" APAGA todo o conteúdo do arquivo antes de escrever.
# Se "saida.txt" já existisse com outro conteúdo, ele seria perdido.
# Se o arquivo não existir, "w" cria um novo automaticamente.

# Note que .write() não adiciona "\n" sozinho — é preciso incluir manualmente
# quando se quer quebrar a linha, diferente do print().


# Para ADICIONAR conteúdo sem apagar o que já existe, usamos o modo "a" (append).
# Tudo que for escrito vai para o FINAL do arquivo.

arquivo = open("saida.txt", "a")
arquivo.write("Terceira linha, adicionada depois\n")
arquivo.close()

# Vamos conferir o resultado:
arquivo = open("saida.txt")
print(arquivo.read())
arquivo.close()


# Resumo dos modos mais usados até aqui:
#
#   "r"  -> leitura (padrão). Erro se o arquivo não existir.
#   "w"  -> escrita. Apaga o conteúdo existente, ou cria o arquivo se não existir.
#   "a"  -> escrita no final (append). Mantém o conteúdo existente, ou cria o arquivo.
#
# Existem outros modos menos comuns, como "r+" (leitura e escrita sem apagar)
# e "x" (cria o arquivo, mas dá erro se ele já existir). Vale conhecer que
# existem, mas não são o foco agora.


# Reescrevendo o exercício de cadastro de alunos (Aula 2) salvando em arquivo
# em vez de só exibir na tela:

def cadastrar_pessoa():
    nome = input("Nome: ")
    idade = input("Idade: ")
    return nome, idade

arquivo = open("cadastro.txt", "w")

for _ in range(3):
    nome, idade = cadastrar_pessoa()
    arquivo.write(nome + "," + idade + "\n")

arquivo.close()

print("Cadastro salvo em cadastro.txt")
