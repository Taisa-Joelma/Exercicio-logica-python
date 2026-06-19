print("Dicionario de nomes")
contador = 0
def chocolate():
    nome=input("Digite um nome: ")
    with open("palavra.txt", "a") as arquivo:
        arquivo.write(f"{nome}\n")
    print("==Registrado==")
    
chocolate()
while True:
    oq=input("Deseja continuar(Y/N): ").strip().upper()
    if oq=="Y":
        chocolate()
    elif oq=="N":
        break
    else:
        print("Digite uma opção Válida")
with open("palavra.txt", 'r') as arquivo:
    for linha in arquivo:
        print(linha.strip())
        contador+=1

print(f"O arquivo possui {contador} nomes registrados!")

arquivo.close()