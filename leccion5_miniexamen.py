#contador = 0


numero = 6

for i in range(1, 11):
    print(numero, "x", i, "=", numero * i)


suma_de_pares = 0
for i in range(1, 51):
   if i % 2 == 0:
      suma_de_pares += i

print("La suma de los numeros pares es", suma_de_pares)



temperatura = 15

if temperatura < 5:
    print("Helada")
elif temperatura <= 15:
    print("Fria")
elif temperatura <= 25:
    print("Templada")
else:
    print("Calurosa")


for i in range(1, 31):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)