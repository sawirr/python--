#Usando append(), agregá el número 100 al final de la lista.
#Usando remove(), sacá el primer número que hayas puesto en la lista.

#frutas[0] = "pera"          # Reemplaza "manzana" por "pera"
#frutas.append("kiwi")       # Agrega "kiwi" al final
#frutas.remove("banana")     # Quita "banana" (busca por valor, no por índice)
#print(len(frutas))          # len() te da la cantidad de elementos

numeros = [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]

for numero in numeros:
    if numero % 2 == 0:
        print(numero, "es par")
    else:
        print(numero, "es impar")

numeros.append(100)
numeros.remove(10)

print(numeros)
print(len(numeros))