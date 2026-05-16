numero = int(input('Digite um número para saber se ele é par ou impar: '))

eimpar = (numero % 2) == 1

if eimpar:
	print('É impar')
else:
	print('É par')
