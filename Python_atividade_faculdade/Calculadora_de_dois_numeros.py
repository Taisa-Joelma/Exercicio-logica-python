print("Olá! Seja bem-vindo")
def soma():
    total=num1+num2
    print(f"O total da Soma é ", total)

def subtracaoo():
    total=num1-num2
    print(f"O total da Subtração é ", total)

def multiplicacao():
    total=num1*num2
    print(f"O total da Multiplicação é ", total)

def divisao():
    total=num1/num2
    print(f"O total da Divisão é ", total)
    
print("Me diga 2 números para eu calcular!")
num1=int(input("Primeiro número: "))
num2=int(input("Segundo número: "))
print(f"Agora me diga qual vai ser seu calculo? \n1-Soma \n2-Sutração \n3-Multiplicação \n4-Divisão")
num=int(input("Digite o número da Operação:"))
if num==1:
    soma()
elif num==2:
    subtracaoo()
elif num==3:
    multiplicacao()
elif num==4:
    divisao()
else:
    print("Operação inválida!")