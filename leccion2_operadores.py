#a = 10
#b = 3

#print(a + b)   # Suma -> 13
#print(a - b)   # Resta -> 7
#print(a * b)   # Multiplicación -> 30
#print(a / b)   # División -> 3.3333333333333335 (siempre da float)
#print(a // b)  # División entera -> 3 (descarta los decimales)
#print(a % b)   # Módulo (resto de la división) -> 1
#print(a ** b)  # Potencia -> 1000 (10 elevado a la 3)

#print(a == b)  # Igual a -> False
#print(a != b)  # Distinto de -> True
#print(a > b)   # Mayor que -> True
#print(a < b)   # Menor que -> False
#print(a >= b)  # Mayor o igual -> True
#print(a <= b)  # Menor o igual -> False

#tiene_18 = True
#tiene_dni = False

#print(tiene_18 and tiene_dni)  # AND -> True solo si ambas son True -> False
#print(tiene_18 or tiene_dni)   # OR -> True si al menos una es True -> True
#print(not tiene_18)            # NOT -> invierte el valor -> False

#print("Tengo " + edad + " años")   # Esto tira ERROR
#print("Tengo " + str(edad) + " años")   # Esto sí funciona

precio = 450000
descuento = 20

monto_descuento = precio * descuento / 100

precio_final = precio - monto_descuento

print("El precio final es:", precio_final)
print("Mi precio final es:", str(precio_final) + " pesos")

es_par = precio_final % 2 == 0
print(es_par)