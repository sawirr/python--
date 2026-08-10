#def es_par(numero):
#    if numero % 2 == 0:
#        return True
#    else:
#        return False

#resultado1 = es_par(11)
#resultado2 = es_par(610)
#resultado3 = es_par(3)

#print(resultado1)

#def sumar(a, b):
#    resultado = a + b
#    return resultado

#total = sumar(5, 3)
#print(total)   # 8

def calcular_promedio(lista_numeros):
    suma = 0
    for calcular in lista_numeros:
        suma = suma + calcular

    promedio = suma / len(lista_numeros)
    return promedio

promedio = round(calcular_promedio([2, 10, 9, 9, 6, 7, 5]), 2)
promedio2 = round(calcular_promedio([202, 110, 59, 9, 11, 72, 1]), 2)

print(promedio2)