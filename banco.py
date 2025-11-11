from conta import Conta

class Banco:
    def __init__(self):
        self.contas = []        # Dynamic list of accounts
        self.proximo_id = 1001  # First account number

    def cadastrar(self, titular, saldo_inicial=0.0):
        conta = Conta(self.proximo_id, titular, saldo_inicial)
        self.contas.append(conta)
        print(f"Conta criada com sucesso! Número: {self.proximo_id}")
        self.proximo_id += 1

    def procurar_conta(self, numero):
        for conta in self.contas:
            if conta.get_numero() == numero:
                return conta
        return None

    def creditar(self, numero, valor):
        conta = self.procurar_conta(numero)
        if conta:
            conta.creditar(valor)
        else:
            print("Conta inexistente!")

    def debitar(self, numero, valor):
        conta = self.procurar_conta(numero)
        if conta:
            conta.debitar(valor)
        else:
            print("Conta inexistente!")

    def saldo(self, numero):
        conta = self.procurar_conta(numero)
        if conta:
            print(f"Saldo da conta {numero}: R$ {conta.get_saldo():.2f}")
        else:
            print("Conta inexistente!")

    def transferir(self, origem, destino, valor):
        conta_origem = self.procurar_conta(origem)
        conta_destino = self.procurar_conta(destino)

        if conta_origem and conta_destino:
            if conta_origem.get_saldo() >= valor:
                conta_origem.debitar(valor)
                conta_destino.creditar(valor)
                print(f"Transferência de R$ {valor:.2f} realizada com sucesso!")
            else:
                print("Saldo insuficiente na conta de origem!")
        else:
            print("Conta(s) inexistente(s)!")

    def remover_conta(self, numero):
        conta = self.procurar_conta(numero)
        if conta:
            self.contas.remove(conta)
            print(f"🗑️ Conta {numero} removida com sucesso.")
        else:
            print("Conta inexistente!")

    def listar_contas(self):
        if not self.contas:
            print("Nenhuma conta cadastrada.")
        else:
            print("\n=== CONTAS CADASTRADAS ===")
            for conta in self.contas:
                print(conta)

