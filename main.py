from banco import Banco

def exibir_menu():
    print("\n=== MENU BANCO ===")
    print("1. Cadastrar nova conta")
    print("2. Consultar saldo")
    print("3. Depositar (creditar)")
    print("4. Sacar (debitar)")
    print("5. Transferir")
    print("6. Listar todas as contas")
    print("7. Remover conta")
    print("0. Sair")

def main():
    banco = Banco()

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            titular = input("Nome do titular: ")
            saldo_inicial = float(input("Saldo inicial: "))
            banco.cadastrar(titular, saldo_inicial)

        elif opcao == "2":
            numero = int(input("Número da conta: "))
            banco.saldo(numero)

        elif opcao == "3":
            numero = int(input("Número da conta: "))
            valor = float(input("Valor do depósito: "))
            banco.creditar(numero, valor)

        elif opcao == "4":
            numero = int(input("Número da conta: "))
            valor = float(input("Valor do saque: "))
            banco.debitar(numero, valor)

        elif opcao == "5":
            origem = int(input("Conta origem: "))
            destino = int(input("Conta destino: "))
            valor = float(input("Valor da transferência: "))
            banco.transferir(origem, destino, valor)

        elif opcao == "6":
            banco.listar_contas()

        elif opcao == "7":
            numero = int(input("Número da conta a remover: "))
            banco.remover_conta(numero)

        elif opcao == "0":
            print("Encerrando o sistema...")
            break

        else:
            print("Opção inválida, tente novamente!")

if __name__ == "__main__":
    main()

