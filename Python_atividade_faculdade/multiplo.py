a=int(input("Digite o número: "))
b=int(input("Digite o número: "))
    
print(f"Primeiro valor é {a} e Segundo Número {b}")
if a==0 or b==0:
    print("Não é possível realizar a operação")
elif a%2==0:
    print("É Múltiplo")
else:
    print("Nâo é múltiplo")
