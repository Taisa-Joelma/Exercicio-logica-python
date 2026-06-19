#rapaiz que barra
def celcioss(x):
    cel = x*1.8+32
    return cel
def fahrenheit(x):
    fahrr = (x-32)/1.8
    return fahrr
print("===Conversor de Temperatura===")
y = int(input("1-Celsius para Fahrenheit\n2-Farenheit para Celsius\nOpção: "))
x = float(input("Digite a Temperatura: "))

if y==1:
    a = celcioss(x)
    print(f"Farenheit: {a:.2f}")
elif y==2:
    a = fahrenheit(x)
    print(f"Celsius: {a:.2f}")
else:
    print("Opção Inválida")