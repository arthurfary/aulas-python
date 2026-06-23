# Usos comuns de classes: __str__, gerenciar coleções e integrar com arquivos.


# --- __str__: representação legível ---

# Por padrão, print(objeto) mostra algo como <__main__.ContaBancaria object at 0x...>.
# Definir __str__ corrige isso.

class ContaBancaria:
    def __init__(self, titular):
        self.titular = titular
        self.saldo = 0.0
        self.historico = []

    def depositar(self, valor):
        self.saldo += valor
        self.historico.append(f"Depósito:    +R${valor:.2f}")

    def sacar(self, valor):
        if valor > self.saldo:
            print(f"Saldo insuficiente para sacar R${valor:.2f}.")
            return
        self.saldo -= valor
        self.historico.append(f"Saque:       -R${valor:.2f}")

    def __str__(self):
        return f"{self.titular} | Saldo: R${self.saldo:.2f}"


conta = ContaBancaria("Maria")
conta.depositar(1500.0)
print(conta)   # Maria | Saldo: R$1500.00


# --- Classe gerenciando uma coleção ---

# Em vez de uma lista solta de dicionários, encapsulamos a lista e as
# operações sobre ela em uma classe.

class Banco:
    def __init__(self, nome):
        self.nome = nome
        self.contas = []

    def abrir_conta(self, titular):
        conta = ContaBancaria(titular)
        self.contas.append(conta)
        return conta   # retorna a conta para que o chamador possa usá-la

    def buscar_conta(self, titular):
        for conta in self.contas:
            if conta.titular == titular:
                return conta
        return None    # retorna None se não encontrou

    def total_em_depositos(self):
        return sum(c.saldo for c in self.contas)

    def listar(self):
        print(f"=== {self.nome} ===")
        for conta in self.contas:
            print(f"  {conta}")
        print(f"  Total em depósitos: R${self.total_em_depositos():.2f}")


banco = Banco("Banco Python")

c1 = banco.abrir_conta("Maria")
c2 = banco.abrir_conta("Pedro")
c3 = banco.abrir_conta("Jonas")

c1.depositar(2000.0)
c2.depositar(500.0)
c3.depositar(1200.0)
c2.sacar(100.0)

banco.listar()


# --- Combinando com arquivos (Aula 3) ---

# Salvar o estado do banco em um arquivo e recarregá-lo depois.

def salvar_banco(banco, caminho):
    with open(caminho, "w") as arquivo:
        for conta in banco.contas:
            arquivo.write(f"{conta.titular},{conta.saldo:.2f}\n")


def carregar_banco(nome, caminho):
    banco = Banco(nome)
    with open(caminho) as arquivo:
        for linha in arquivo:
            titular, saldo = linha.strip().split(",")
            conta = banco.abrir_conta(titular)
            conta.depositar(float(saldo))
    return banco


salvar_banco(banco, "contas.txt")

banco_recarregado = carregar_banco("Banco Python (recarregado)", "contas.txt")

print()
banco_recarregado.listar()
