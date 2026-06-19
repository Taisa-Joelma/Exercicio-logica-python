b=0
a=0
for i in range(3):
    idade = int(input("idade: "))
    peso = float(input("peso: "))
    if peso>90:
        a+=1
    b=b+idade
    
media = b/7
print(f" {a} pessoas com mais de 90Kg e a média idade é de: {media:.2f}")