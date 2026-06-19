banana = True
while banana:
    num = int(input("Digite um número: "))
    num = num*3
    print(f"O triplo do número: {num}")
    cont = input("Deseja continuar: ")
    if cont.upper() == "N":
        banana = False
    