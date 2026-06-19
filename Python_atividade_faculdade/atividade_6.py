def primo(numero):
    if numero >=2:
        for i in range(2, numero):
            if not(numero % i):
                return False
    else:
        return False
    return True
    
num = float(input("Digite um número: "))
if (primo(num)==True):
    print("Eh primo")
else:
    print("Num é primo")
    