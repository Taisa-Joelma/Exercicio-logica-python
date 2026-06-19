base=float(input('Informe base: '))
altura=float(input('Informe a altura: '))
if((base < 0) or (altura < 0)):
    print('Entre com valores positivos para base e altura')
else:
    area = (base * altura)
    print('A area é: {0}'.format(area))