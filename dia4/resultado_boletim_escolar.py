nome = str(input('Qual seu nome?'))
nota1 = float(input('Qual foi sua 1° nota?'))
nota2 = float(input('Qual foi sua 2° nota?'))
nota3 = float(input('Qual foi sua 3° nota?'))

media = (nota1 + nota2 + nota3) / 3

print('=====BOLETIM ESCOLAR=====')
print('Aluno: ', nome)
print('Nota 1: ', nota1)
print('Nota 2: ', nota2)
print('Nota 3: ', nota3)
print('Média: ', media)
print('===========================')

if media <= 3:
    print('Perdeu')
elif media > 3 and media < 7:
    print('Recuperação')
elif media >= 7:
    print('Passou')
