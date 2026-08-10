'''

archivo = open("datos.txt", "w")
archivo.write("Hola, este es mi primer archivo\n")
archivo.write("Segunda línea\n")
archivo.close()

open("datos.txt", "w") abre (o crea, si no existe) un archivo llamado datos.txt, en modo "w" (write = escritura).

.write() escribe texto adentro. El \n al final es un salto de línea

.close() cierra el archivo - IMPORTANTE

Cuidado con el modo "w": si el archivo ya existía con contenido
"w" borra todo lo anterior y empieza de cero. Si en cambio querés agregar al final sin borrar lo que había, existe el modo "a" (append)

archivo = open("datos.txt", "r")
contenido = archivo.read()
print(contenido)
archivo.close()

"r" (read = lectura).
.read() trae todo el contenido del archivo como un solo string.

archivo = open("datos.txt", "r")
for linea in archivo:
    print(linea)
archivo.close()

Esto recorre el archivo, y en cada vuelta linea tiene el contenido de una línea del archivo


with open("datos.txt", "r") as archivo:
    contenido = archivo.read()
    print(contenido)
#Fijate que no hay .close() en ningún lado — Python se encarga solo, apenas termina el bloque indentado del with



'''

with open("notas_alumno.txt", "w") as archivo:
    archivo.write("Matematica: 7\n")
    archivo.write("Practicas de lenguaje: 9\n")
    archivo.write("Biologia: 5.5\n")
    archivo.write("Educacion fisica: 10\n")
    archivo.write("Historia: 8\n")


with open("notas_alumno.txt", "r") as archivo:
    contenido = archivo.read()
    print(contenido)
    archivo

with  open("notas_alumno.txt", "a") as archivo:
    archivo.write("Musica: 7")


contador = 1
with open("notas_alumno.txt", "r") as archivo:
    for linea in archivo: 
        print(linea.strip(), "Materia numero:", contador)
        contador += 1 
