class ContaBancaria:
    """
    Cria uma conta bancária e permite fazer saques e depósitos.
    """

    def __init__(self, id, nome, saldo):
            self.id = id
            self.titular = nome
            self.saldo = saldo
            print(f"Conta {self.id} criada para {self.titular} com saldo inicial de R$ {self.saldo:,.2f}.")

    def __str__(self):
        return f"Conta {self.id} - Titular: {self.titular} - Saldo: R$ {self.saldo:,.2f}"

    def depositar(self, valor):
        self.saldo += valor
        print(f"Depósito de R$ {valor:,.2f} realizado com sucesso na conta {self.id}.")
    
    def sacar(self, valor):
        if valor > self.saldo:
            print(f"Saldo insuficiente para saque de R$ {valor:,.2f} na conta {self.id}. Saldo atual: R$ {self.saldo:,.2f}.")
        else:
            self.saldo -= valor   
            print(f"Saque de R$ {valor:,.2f} realizado com sucesso na conta {self.id}.") 





c1 = ContaBancaria(112, "Gustavo", 3000)
c1.depositar(500)
c1.sacar(2000)
c1.sacar(2_000_000)
print(c1.__doc__)
print(c1)


