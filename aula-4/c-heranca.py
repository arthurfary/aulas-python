# Herança: uma classe pode ser criada a partir de outra,
# aproveitando tudo que ela já tem.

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

    def extrato(self):
        print(f"=== Extrato: {self.titular} ===")
        for linha in self.historico:
            print(f"  {linha}")
        print(f"  Saldo atual: R${self.saldo:.2f}")


# ContaPoupanca é uma subclasse (ou classe filha) de ContaBancaria.
# Tudo que ContaBancaria tem, ContaPoupanca também tem.

SALDO_MINIMO = 100.0   # poupança exige que este valor permaneça na conta

class ContaPoupanca(ContaBancaria):
    def __init__(self, titular, taxa_juros):
        super().__init__(titular)        # chama o __init__ da classe pai
        self.taxa_juros = taxa_juros     # ex: 0.005 = 0,5% ao mês

    # Método novo: não existe em ContaBancaria.
    def render_juros(self):
        rendimento = self.saldo * self.taxa_juros
        self.depositar(rendimento)       # aproveita o método herdado
        self.historico[-1] = self.historico[-1].replace("Depósito", "Rendimento")

    # Override: substitui o método "sacar" da classe pai.
    # A poupança tem uma regra extra: o saldo não pode cair abaixo do mínimo.
    def sacar(self, valor):
        if self.saldo - valor < SALDO_MINIMO:
            print(f"Saque não permitido: a poupança exige saldo mínimo de R${SALDO_MINIMO:.2f}.")
            return
        self.saldo -= valor
        self.historico.append(f"Saque:       -R${valor:.2f}")


# Testando:
corrente = ContaBancaria("Maria")
corrente.depositar(500.0)
corrente.sacar(490.0)    # permitido: saldo vai a R$10
corrente.extrato()

print()

poupanca = ContaPoupanca("Jonas", taxa_juros=0.005)
poupanca.depositar(1000.0)
poupanca.sacar(850.0)    # recusado: saldo ficaria abaixo de R$100
poupanca.sacar(800.0)    # permitido: saldo fica em R$200
poupanca.render_juros()
poupanca.extrato()


# Misturando os dois tipos em uma lista — ambos respondem a "extrato()".
# Isso é chamado de polimorfismo: objetos diferentes, mesma interface.

print("\n--- Todas as contas ---")
contas = [
    ContaBancaria("Pedro"),
    ContaPoupanca("Ana", taxa_juros=0.005),
]
contas[0].depositar(300.0)
contas[1].depositar(800.0)

for conta in contas:
    conta.extrato()   # cada um usa sua própria versão de "sacar", mas o extrato é o mesmo
    print()
