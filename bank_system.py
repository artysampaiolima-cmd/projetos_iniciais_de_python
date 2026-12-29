saldo = 0.0
while True:
    print("1 - Depositar")
    print("2 - Sacar")
    print("3 - Ver Saldo")
    print("4 - Sair")

    opçao = input("Escolha uma opção: ")
    if opçao == "1":
        valor = float(input("Digite o valor a ser depositado: "))
        if valor >= 0:
            saldo += valor
            print(f"Depósito realizado com sucesso! Saldo atual: R${saldo:.2f}")
        else:
            print("Valor inválido. Voçê está duraçooo kkkkk.")

    if opçao == "2":
        valor = float(input("Digite o valor a ser sacado: "))
        if valor >= 0 and valor <= saldo:
            saldo -= valor
            print(f"Saque realizado com sucesso! Saldo atual: R${saldo:.2f}")
        else:
             print("Saldo insuficiente para realizar o saque. Voçê ta achando q é o elon musk?? kkkkkkkk")

    if opçao == "3":
            print(f"Saldo atual: R${saldo:.2f}")

    if opçao == "4":
                print("Saindo do programa...")
                break

