#def es_mayor_de_edad(edad):
#    if edad >= 18:
#        return True
#    else:
#        return False

#edades = es_mayor_de_edad(17)
#edades1 = es_mayor_de_edad(19)
#edades2 = es_mayor_de_edad(41)

#print(edades)

#...............................................................................................

#def contar_pares(lista_numeros):
#    suma = 0

#    for calcular in lista_numeros:
#        if calcular % 2 == 0:
#            suma += 1

#    return suma

#resultado = contar_pares([1, 2, 2, 3 ,1 ,6, 7, 2])
#print(resultado)

#..................................................................................................

#def calcular_descuentos(precio, porcentaje):
#    monto_descuento = precio * porcentaje / 100
#    precio_final = precio - monto_descuento

#    return precio_final

#total = calcular_descuentos(114999, 10)
#print(total)

#...................................................................................................

def resumen_producto(producto):
    print("El producto", producto["nombre"], "cuesta $", producto["precio"], "y tiene", producto["stock"], "unidades disponibles")

mi_producto = {
    "nombre": "Pinguino de porcelana",
    "precio": 30199,
    "stock": 30
}

resumen_producto(mi_producto)