import random
secreto=0
cont=0
alea = random.randint(1, 100)

print("---Digite um número entre 1 a 100---")
while alea!=secreto:
    cont+=1
    secreto = int(input("Digite um número: "))
    if secreto>alea:
        print("Aposta Arriscada. Tente um número menor")
    elif secreto<alea:
        print("Aposta segura. Tente número maior")
        
print(f"Voce acertou {alea} em {cont} tentativas")