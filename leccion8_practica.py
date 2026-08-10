#palabra = "Programacion en VsCode"
#vocales = []

#for letra in palabra:
#    if letra == "a" or letra == "e" or letra == "i" or letra == "o" or letra == "u":
#        vocales.append(letra)

#print("La cantidad de vocales en la horaciones es", len(vocales))

#-------------------------------------------------------------------------------------------

#a = 15
#b = 137
#c = 311

#if a > b and a > c:
#    print(a)
#elif b > a and b > c:
#    print(b)
#else:
#    print(c)

#--------------------------------------------------------------------------------------------

#numero = 6161234
#suma_digitos = 0

#while numero > 0:
#    ultimo_digito = numero % 10
#    suma_digitos += ultimo_digito
#    numero = numero // 10


#-----------------------------------------------------------------------------------------------

#for numero in range(1, 6):
#    for i in range(1, 11):
#        print(numero, "x", i, "=", numero * i)  

#------------------------------------------------------------------------------------------


for i in range(1, 10001):
    suma_divisores = 0

    for j in range(1, i):
        if i % j == 0:
            suma_divisores += j
    
    if suma_divisores == i:
        print(i, "Es perfecto")
