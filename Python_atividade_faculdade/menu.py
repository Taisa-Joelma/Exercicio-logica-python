escola = {}

while True:
    print("\n1 - Cadastro\n2 - Listar\n3 - Buscar\n4 - Sair")
    num = int(input("Opção: "))
    if num==1:
        print("---Cadastro---")
        nome = input("Nome do aluno: ")
        nota = float(input("Nota: "))
        escola[nome] = nota
        
    elif num==2:
        print("---Lista de Cadastro---")
        if escola.values():    
            for nome, nota in escola.items():
                print(f"Aluno: {nome}\nNota: {nota}\n--- ---")
        else:
            print("Não tem alunos registrados")
    elif num==3:
        print("---Busca---")
        procurado = input("Nome do Aluno: ")
        if procurado in escola:
            print(f"Aluno = {procurado}\nNota = {escola[procurado]}")
        else:
            print("Aluno inexistente")
    elif num==4:
        print("---Saindo---")
        break
    else:
        print("Opção Inválida")