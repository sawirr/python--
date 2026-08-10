#Cuidado clave con while: si te olvidás de actualizar la variable de la condición (en este caso contador += 1), el loop nunca termina — se llama loop infinito y suele colgarte el programa. Si te pasa, podés cortar la ejecución en la terminal con Ctrl + C.

#while contador < 5:
#    print(contador)
#    contador += 1   # Equivale a: contador = contador + 1

#while: cuando repetís hasta que se cumpla (o deje de cumplirse) una condición



#for i in range (1, 21):
#    if i % 2 == 0:
#        print(i, "es par")
#    else:
#        print(i,"es impar")

contador = 10

while contador >= 1:
    print(contador)
    contador -= 1

print ("Despegue!")


#for i in range(1, 100):
#    if i % 7 == 0 and i % 3 == 0:
#        print(i)
#        break