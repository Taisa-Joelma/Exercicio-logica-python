def epar(numero):
    if numero%2 == 0:
        return True
    else:
        return False
    
while True:
    print("===EH PAR?===")
    num = float(input("Digite um número: "))
    if epar(num)==True:
        print("Eh par!!!!!!!!")
    else:
        print("Eh impar!!!!!!!")
    respo = input("Deseja continuar? (N=sair)")
    if respo.upper()=="N":
        print("Saindo....")
        break