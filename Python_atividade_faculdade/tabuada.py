try:    
    num = int(input("Digite um número: "))
except:
    print("Erro | Tente Novamente")
else:
    for i in range(1, 11):
        print(f"{num} X {i} = {i*num}")