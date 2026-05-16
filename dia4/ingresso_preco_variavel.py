dinheiro = float(input('Olá, cada  ingresso custa R$30,00. Quantos reais você tem?'))
idade = int(input('Qual sua idade?'))

if idade <= 12:
    print('Você não paga nada, aproveite seu filme!')
elif idade > 12 and idade <= 17:
    if dinheiro >= 15:
        print('Você paga metade, aqui seu troco:')
        troco = dinheiro - 15
        print(f'Aqui seu troco: {troco}')
    else:
        print('Você não tem o dinheiro, sinto muito..')
elif idade > 17:
    if dinheiro == 30:
        print('Ingresso para adulto.. aproveite seu filme!')
    elif dinheiro > 30:
        troco = dinheiro - 30
        print(f'Ingresso para adulto, aqui seu troco: {troco}')
    elif dinheiro < 30:
        print('Você não tem dinheiro, sinto muito...')
