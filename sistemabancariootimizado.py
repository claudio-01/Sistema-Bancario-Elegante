class ContaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.saldo = saldo_inicial
        self.extrato = []

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            self.extrato.append(f"Depósito: +R${valor:.2f}")
            return f"Depósito de R${valor:.2f} realizado com sucesso. Saldo atual: R${self.saldo:.2f}"
        return "Valor de depósito deve ser positivo."

    def sacar(self, valor):
        if valor <= 0:
            return "Valor de saque deve ser positivo."
        if valor > self.saldo:
            return "Saldo insuficiente."
        self.saldo -= valor
        self.extrato.append(f"Saque: -R${valor:.2f}")
        return f"Saque de R${valor:.2f} realizado com sucesso. Saldo atual: R${self.saldo:.2f}"

    def consultar_extrato(self):
        if not self.extrato:
            return "Nenhuma transação realizada."
        extrato_str = f"Extrato da conta de {self.titular}:\n"
        extrato_str += "\n".join(self.extrato)
        extrato_str += f"\nSaldo atual: R${self.saldo:.2f}"
        return extrato_str

def main():
    print("Bem-vindo ao Sistema Bancário!")
    titular = input("Digite o nome do titular da conta: ")
    conta = ContaBancaria(titular)

    while True:
        print("\nMenu:")
        print("1. Depositar")
        print("2. Sacar")
        print("3. Consultar Extrato")
        print("4. Sair")
        opcao = input("Escolha uma opção (1-4): ")

        if opcao == "1":
            try:
                valor = float(input("Digite o valor para depósito: R$"))
                print(conta.depositar(valor))
            except ValueError:
                print("Valor inválido. Digite um número válido.")

        elif opcao == "2":
            try:
                valor = float(input("Digite o valor para saque: R$"))
                print(conta.sacar(valor))
            except ValueError:
                print("Valor inválido. Digite um número válido.")

        elif opcao == "3":
            print(conta.consultar_extrato())

        elif opcao == "4":
            print(f"Obrigado por usar o sistema, {titular}!")
            break

        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()