primeiro_numero = int(input("Numero"))
segundo_numero = int(input("Segundo numero"))

resultadoDaSoma = primeiro_numero + segundo_numero

print("Soma: ", resultadoDaSoma)

numero_de_subtracao = int(input("Numero para subtrair"))
resultadoDaSubtracao = resultadoDaSoma - numero_de_subtracao

print("Subtração: ", resultadoDaSubtracao)

numeroDeMultiplicacao = int(input("Numero para multiplicar"))
resultadoDaMultiplicacao = resultadoDaSubtracao * numeroDeMultiplicacao

print("Multiplicação: ", resultadoDaMultiplicacao)

numero_da_divisao = int(input("Numero para dividir"))

resultadoDaDivisao = resultadoDaMultiplicacao // numero_da_divisao

print("Divisao: ", resultadoDaDivisao)

numero_do_resto = int(input("Numero para resto"))

resultadoDoResto = resultadoDaDivisao % numero_do_resto

print("Resto: ", resultadoDoResto)
