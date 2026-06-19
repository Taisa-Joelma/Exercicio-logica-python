nome = input("Nome: ")
idade = int(input("Idade: "))
max = idade
min = idade
nomemin = nome
nomemaior = nome

for i in range(9):
    nome = input("Nome: ")
    idade = int(input("Idade: "))
    if idade>max:
        max = idade
        nomemaior = nome
    elif idade<min:
        min = idade
        nomemin = nome
        
print(f"Maior\n{nomemaior} tem {max} anos\nMenor\n{nomemin} tem {min} anos")