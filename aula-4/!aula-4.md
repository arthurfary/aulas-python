# Aula 4

Esta aula cobre classes em Python. Assume domínio do conteúdo das Aulas 0, 1, 2 e 3.

## A. O que é uma classe

Uma **classe** é uma forma de agrupar dados e comportamento em um único lugar.
Pense nela como um molde: você define a forma uma vez, e pode criar quantas cópias
(chamadas **instâncias** ou **objetos**) quiser a partir dela.

Ao longo das aulas anteriores, você já usou `dict` para agrupar dados relacionados:

```python
conta = {"titular": "Maria", "saldo": 1500.0}
```

O problema é que dicionários não têm comportamento — são só dados. Uma classe permite
juntar os dados **e** as funções que operam sobre eles:

```python
class ContaBancaria:
    def __init__(self, titular):
        self.titular = titular
        self.saldo = 0.0   # toda conta começa com saldo zero
```

- `class` inicia a definição da classe. O nome segue a convenção **PascalCase**.
- `__init__` é o **construtor** — uma função especial chamada automaticamente toda
  vez que uma nova instância é criada. Nela, você recebe os dados iniciais e os
  armazena no objeto.
- `self` representa a própria instância que está sendo criada. É o primeiro parâmetro
  de todo método, mas não é passado explicitamente na chamada — Python o passa sozinho.
- `self.titular = titular` cria um **atributo**: um dado vinculado àquele objeto específico.

Para criar uma instância, chame a classe como se fosse uma função:

```python
conta1 = ContaBancaria("Maria")
conta2 = ContaBancaria("Pedro")
```

Para acessar os atributos, use o ponto:

```python
print(conta1.titular)   # Maria
print(conta2.saldo)     # 0.0
```

Cada instância é independente — alterar `conta1.saldo` não afeta `conta2.saldo`.

Observe o exemplo em [a-o-que-e-uma-classe.py](./a-o-que-e-uma-classe.py).

## B. Métodos

**Métodos** são funções definidas dentro de uma classe. Eles sempre recebem `self`
como primeiro parâmetro, que dá acesso aos atributos da instância.

```python
class ContaBancaria:
    def __init__(self, titular):
        self.titular = titular
        self.saldo = 0.0
        self.historico = []

    def depositar(self, valor):
        self.saldo += valor
        self.historico.append(f"Depósito: +R${valor:.2f}")

    def sacar(self, valor):
        if valor > self.saldo:
            print(f"Saldo insuficiente para sacar R${valor:.2f}.")
            return
        self.saldo -= valor
        self.historico.append(f"Saque: -R${valor:.2f}")
```

Chamando os métodos:

```python
conta = ContaBancaria("Maria")
conta.depositar(1000.0)
conta.sacar(300.0)
print(conta.saldo)   # 700.0
```

Métodos podem receber qualquer número de argumentos além de `self` — `depositar` e
`sacar` já demonstram isso com `valor`.

E métodos podem chamar outros métodos da mesma classe usando `self`:

```python
def transferir(self, destino, valor):
    self.sacar(valor)          # chama sacar na própria conta
    destino.depositar(valor)   # chama depositar na conta de destino
```

Observe o exemplo em [b-metodos.py](./b-metodos.py).

## C. Herança

**Herança** permite criar uma nova classe a partir de outra, aproveitando tudo que
a classe original já tem e acrescentando ou alterando o que for necessário.

```python
class ContaBancaria:
    def __init__(self, titular):
        self.titular = titular
        self.saldo = 0.0
        self.historico = []

    def depositar(self, valor):
        self.saldo += valor
        self.historico.append(f"Depósito: +R${valor:.2f}")

    def sacar(self, valor):
        if valor > self.saldo:
            print(f"Saldo insuficiente para sacar R${valor:.2f}.")
            return
        self.saldo -= valor
        self.historico.append(f"Saque: -R${valor:.2f}")


SALDO_MINIMO = 100.0

class ContaPoupanca(ContaBancaria):
    def __init__(self, titular, taxa_juros):
        super().__init__(titular)    # chama o __init__ da classe pai
        self.taxa_juros = taxa_juros

    def render_juros(self):
        rendimento = self.saldo * self.taxa_juros
        self.depositar(rendimento)   # aproveita o método herdado
```

- `ContaPoupanca(ContaBancaria)` indica que `ContaPoupanca` **herda** de `ContaBancaria`.
- `super().__init__(...)` chama o construtor da classe pai para inicializar os
  atributos herdados, sem repetir o código.
- `ContaPoupanca` tem acesso a todos os métodos de `ContaBancaria`, como `depositar()`.
  O método `render_juros` inclusive chama `depositar` herdado para registrar o rendimento.

Um método definido na subclasse com o mesmo nome **sobrescreve** o da classe pai:

```python
class ContaPoupanca(ContaBancaria):
    def sacar(self, valor):
        # regra extra: o saldo não pode cair abaixo do mínimo
        if self.saldo - valor < SALDO_MINIMO:
            print(f"Saque não permitido: poupança exige saldo mínimo de R${SALDO_MINIMO:.2f}.")
            return
        self.saldo -= valor
        self.historico.append(f"Saque: -R${valor:.2f}")
```

Isso se chama **override**.

Observe o exemplo em [c-heranca.py](./c-heranca.py).

## D. Usos comuns

### `__str__`: representação legível

`print(conta)` por padrão exibe algo como `<__main__.ContaBancaria object at 0x...>`,
que não é útil. O método especial `__str__` define o que é exibido quando o
objeto é convertido para string — inclusive pelo `print()`:

```python
class ContaBancaria:
    def __init__(self, titular):
        self.titular = titular
        self.saldo = 0.0

    def __str__(self):
        return f"{self.titular} | Saldo: R${self.saldo:.2f}"

conta = ContaBancaria("Maria")
conta.saldo = 1500.0
print(conta)   # Maria | Saldo: R$1500.00
```

### Classes com listas

Um padrão muito comum é usar uma classe para **gerenciar uma coleção** de objetos.
Em vez de uma lista solta de instâncias, você encapsula a lista e as operações
sobre ela em um único lugar:

```python
class Banco:
    def __init__(self, nome):
        self.nome = nome
        self.contas = []

    def abrir_conta(self, titular):
        conta = ContaBancaria(titular)
        self.contas.append(conta)
        return conta

    def buscar_conta(self, titular):
        for conta in self.contas:
            if conta.titular == titular:
                return conta
        return None

    def total_em_depositos(self):
        return sum(c.saldo for c in self.contas)
```

```python
banco = Banco("Banco Python")

c1 = banco.abrir_conta("Maria")
c2 = banco.abrir_conta("Pedro")
c1.depositar(2000.0)
c2.depositar(500.0)

print(banco.total_em_depositos())          # 2500.0
print(banco.buscar_conta("Maria").saldo)   # 2000.0
```

### Combinando com arquivos

Classes se encaixam naturalmente com o que foi visto na Aula 3. Você pode
salvar o estado de uma coleção em um arquivo e recarregá-la depois:

```python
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
```

Observe o exemplo em [d-usos-comuns.py](./d-usos-comuns.py).

## Proposta de Exercícios

### Em aula

1. Crie uma classe `Produto` com os atributos `nome` (str), `preco` (float) e
   `quantidade` (int). Adicione um método `valor_total` que retorna `preco * quantidade`.
   Adicione também um método `__str__` que exibe o produto de forma legível, por exemplo:
   `"Notebook — R$3500.00 (5 unidades)"`. Fora da classe, crie pelo menos três instâncias
   e imprima cada uma usando `print()`.

2. Crie uma classe `Carrinho` que gerencia uma lista de objetos `Produto`.
   Ela deve ter: um atributo `itens` (lista, inicialmente vazia); um método `adicionar`
   que recebe um `Produto` e o adiciona à lista; um método `total` que soma o `valor_total`
   de todos os produtos e retorna o resultado; e um método `resumo` que imprime cada produto
   e, ao final, o total do carrinho. Fora das classes, monte um carrinho com três produtos
   e chame `resumo()`.

3. Crie uma classe `ContaBancaria` com os atributos `titular` (str) e `saldo` (float,
   iniciando em `0.0`). Adicione os métodos `depositar(valor)` e `sacar(valor)`. O método
   `sacar` deve verificar se há saldo suficiente — se não houver, exiba uma mensagem de erro
   e não altere o saldo. Adicione um `__str__` que mostre o titular e o saldo atual.
   Teste criando uma conta, fazendo depósitos e saques, inclusive um saque inválido.

### Tarefa

1. Relembre o exercício de cadastro de pessoas das aulas anteriores. Crie uma classe `Pessoa`
   com os atributos `nome` (str) e `idade` (int), e um método `e_maior_de_idade` que retorna
   `True` se a idade for maior ou igual a 18. Crie também uma função (fora da classe)
   `cadastrar_pessoa` que usa `input` para pedir nome e idade e retorna uma instância de
   `Pessoa`. Fora da função, crie uma lista e use um `for` com `range` para cadastrar
   três pessoas. Ao final, exiba apenas as maiores de idade.

2. Crie uma classe `Biblioteca` que gerencia uma coleção de livros. Cada livro deve ser
   representado por um dicionário com `"titulo"` e `"autor"` — você não precisa criar uma
   classe separada para isso. A `Biblioteca` deve ter: um método `adicionar(titulo, autor)`;
   um método `buscar(titulo)` que retorna o dicionário do livro se encontrado, ou `None`
   caso contrário; e um método `listar` que imprime todos os livros. Teste adicionando pelo
   menos quatro livros e buscando por um que existe e um que não existe.

3. Crie uma classe `HistoricoDeNotas` com o atributo `notas` (lista, inicialmente vazia).
   Adicione um método `registrar(nota)` que adiciona a nota à lista. Adicione um método
   `media` que calcula e retorna a média. Adicione um método `melhor` que retorna a maior
   nota, e um método `pior` que retorna a menor. Por último, crie uma subclasse
   `HistoricoComMeta` que herda de `HistoricoDeNotas` e recebe um argumento extra `meta`
   no `__init__`. Essa subclasse deve ter um método `bateu_meta` que retorna `True` se
   a média for maior ou igual à meta. Teste ambas as classes.

- Não hesite de procurar na internet documentações e exemplos.
- Evite usar IA.
