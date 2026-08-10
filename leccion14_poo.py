'''


class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

classProducto: — defi nís una clase nueva llamada Producto

__init__ — es un método especial que se ejecuta automáticamente cada vez que creás un objeto nuevo de esta clase.
 Es el "constructor" — configura los datos iniciales del objeto.

 self.nombre = nombre — esto guarda el valor recibido en el atributo nombre de este objeto específico.


producto1 = Producto("Monitor", 209999, 50)


print(producto1.nombre)   # "Monitor"
print(producto1.precio)   # 209999

S: FUNCIONES QU
METODOE LE PERTENECEN AL OBJETO

class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def resumen(self):
        print("El producto", self.nombre, "cuesta $", self.precio, "y tiene", self.stock, "unidades")

producto1 = Producto("Monitor", 209999, 50)
producto1.resumen()

#resumen(self) recibe self (para poder acceder a los datos del propio objeto), pero cuando lo llamás (producto1.resumen()), no le pasás nada entre paréntesis
— Python entiende automáticamente que self es producto1.



producto1 = Producto("Monitor", 209999, 50)
producto2 = Producto("Teclado", 45000, 100)

producto1.resumen()
producto2.resumen()


'''

class Alumno:
    def __init__(self, nombre, edad, promedio):
        self.nombre = nombre
        self.edad = edad
        self.promedio = promedio

    def esta_aprobado(self):
        if self.promedio >= 6:
            return True
        else:
            return False

    def presentarse(self):
        print("Hola, soy", self.nombre, "tengo", self.edad, "años y mi promedio es", self.promedio)

alumno1 = Alumno("Tadeo", 17, 4.5)

alumno2 = Alumno("Juan", 14, 9)


alumno1.presentarse()
print(alumno1.esta_aprobado())

alumno2.presentarse()
print(alumno2.esta_aprobado())
