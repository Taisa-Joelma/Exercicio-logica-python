saldo = 0.00
while True:
    try:
        print("=====================\n(1) Consulta saldo\n(2) Saque\n(3) Depósito\n(4) Sair")
        opcao = float(input("Opção: "))
        if opcao==1:
            print("=== Consulta saldo ===")
            print(f"Seu saldo é de R${saldo}")
        elif opcao==2:
            print("=== Saque ===")
            retirar = float(input("Quanto deseja retirar: "))
            if retirar>saldo:
                print("Saldo Insuficiente")
            else:
                saldo = saldo-retirar
                print(f"Seu saldo atual é R${saldo}")
        elif opcao==3:
            print("=== Depósito ===")
            por = float(input("Quanto deseja depósitar(mínimo R$1): "))
            if por<1:
                print("Depósito inválido")
            else:
                saldo=saldo+por
                print(f"Seu saldo atual é R${saldo}")
        elif opcao==4:
            print("Saindo...")
            break
        else:
            print("Opção Inválida")
    except:
        print("Apenas números")