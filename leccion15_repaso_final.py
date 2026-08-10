#def clasificar_edad(edad):
#    if edad < 13:
#        return ("Niño")
#    elif edad >= 13 and edad <= 17: 
#        return ("Adolescente")
#    else:
#        return ("Adulto")


#edad1 = clasificar_edad(19)
#edad2 = clasificar_edad(20)
#edad3 = clasificar_edad(15)

#print(edad2)



#def resumen_lista(numeros):
#    suma_total = 0
#    cantidad_pares = 0

#    for numero in numeros:
#        suma_total = suma_total + numero
#        if numero % 2 == 0:
#            cantidad_pares += 1

#    promedio= suma_total / len(numeros)

#    resultado = {
#        "suma": suma_total,
#        "promedio":promedio,
#        "cantidad_pares":cantidad_pares
#    }

#    return resultado


#listovich = resumen_lista([37, 688, 1, 81, 2, 10])    

#lista2 = resumen_lista([11, 61, 681, 1000, 6, 1])

#print(lista2)




#def dividir_seguro(a, b):
#    try:
#        resultado = a / b
#        return resultado
#    except ZeroDivisionError:
#        print("Error: no se puede dividir por cero")


#division1 = dividir_seguro(3, 0)
#print(division1)

#division2 = dividir_seguro(12, 2)
#print(division2)


#class Alumno:
#    def __init__(self, nombre, edad, promedio):
#        self.nombre = nombre
#        self.edad = edad
#        self.promedio = promedio

#    def presentarse(self):
#        print("Hola soy", self.nombre, "tengo", self.edad, "años y mi promedio es", self.promedio)

#alumno1 = Alumno("Ramon", 16, 4.5)
#alumno2 = Alumno("Tomas", 12, 9)
#alumno3 = Alumno("Gonzalo", 19, 8)

#alumno1.presentarse()
#alumno2.presentarse()
#alumno3.presentarse()

#with open("alumnos.txt", "w") as archivo:
#    archivo.write(alumno1.nombre + " - " + str(alumno1.edad) + " años - promedio " + str(alumno1.promedio) + "\n")
#    archivo.write(alumno2.nombre + " - " + str(alumno2.edad) + " años - promedio " + str(alumno2.promedio) + "\n")
#    archivo.write(alumno3.nombre + " - " + str(alumno3.edad) + " años - promedio " + str(alumno3.promedio) + "\n")


#with open("alumnos.txt", "r") as archivo:
#    contenido = archivo.read()
#    print(contenido)
#    archivo





def procesar_alumno(lista_alumnos):
    total_aprobados = 0

    for alumno in lista_alumnos:
        if (alumno["promedio"]) >= 6:
            print(f"{alumno['nombre']}: aprobado")
            total_aprobados += 1
        else:
            print(f"{alumno['nombre']}: desaprobado")

    return total_aprobados

lista_alumnos = [
    {"nombre": "Roman", "promedio": 6.5},
    {"nombre": "Santo", "promedio": 9},
    {"nombre": "Dario", "promedio": 5},
    {"nombre": "Judas", "promedio": 7},
    {"nombre": "Valentin", "promedio": 8.2},
    {"nombre": "Tameo", "promedio": 2}
]


resultado = procesar_alumno(lista_alumnos)
print("\ntotal aprobados", resultado)