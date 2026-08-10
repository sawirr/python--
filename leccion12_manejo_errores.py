'''
-----------------sintaxis basica----------------------------

try:
    numero = int(input("Ingresá un número: "))
    print("El doble es:", numero * 2)
except:
    print("Eso no era un número válido")

input() le pide al usuario que escriba algo en la terminal, y lo que escriba queda guardado como texto. int() convierte ese texto a número entero    

CAPTURAR ERROR ESPCIFICO:

try:
    numero = int(input("Ingresá un número: "))
    resultado = 100 / numero
    print("Resultado:", resultado)
except ValueError:
    print("Eso no es un número válido")
except ZeroDivisionError:
    print("No se puede dividir por cero") 

    
else y finally (opcionales, pero útiles)

else: se ejecuta solo si no hubo ningún error en el try.
finally: se ejecuta siempre, haya habido error o no (útil para "limpieza", como cerrar un archivo).
    
'''

try:
    numero = int(input("Ingresa un numero: "))
    resultado = 100 / numero
    print("Resultado:", resultado)
except ValueError:
    print("No es un numero valido")
except ZeroDivisionError:
    print("No es posible dividir por 0")