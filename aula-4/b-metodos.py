# Métodos são funções definidas dentro de uma classe.
# Eles sempre recebem "self" como primeiro parâmetro — é o que dá acesso
# aos atributos do objeto. Python passa o "self" automaticamente na chamada.

class ContaBancaria:
    def __init__(self, titular):
        self.titular = titular
        self.saldo = 0.0
        self.historico = []   # lista de strings descrevendo cada movimentação

    # Método que modifica o estado do objeto e registra no histórico.
    def depositar(self, valor):
        self.saldo += valor
        self.historico.append(f"Depósito:    +R${valor:.2f}")

    # Método que verifica uma condição antes de agir.
    def sacar(self, valor):
        if valor > self.saldo:
            print(f"Saldo insuficiente para sacar R${valor:.2f}.")
            return
        self.saldo -= valor
        self.historico.append(f"Saque:       -R${valor:.2f}")

    # Método que chama outro método da mesma classe via self.
    def transferir(self, destino, valor):
        self.sacar(valor)          # chama sacar na própria conta
        destino.depositar(valor)   # chama depositar na conta de destino

    # Método que lê os atributos para montar um relatório.
    def extrato(self):
        print(f"=== Extrato: {self.titular} ===")
        for linha in self.historico:
            print(f"  {linha}")
        print(f"  Saldo atual: R${self.saldo:.2f}")


# Criando contas e usando os métodos.
conta_maria = ContaBancaria("Maria")
conta_pedro = ContaBancaria("Pedro")

conta_maria.depositar(2000.0)
conta_maria.sacar(300.0)
conta_maria.transferir(conta_pedro, 500.0)
conta_maria.sacar(9999.0)   # deve recusar

print()
conta_maria.extrato()
print()
conta_pedro.extrato()
