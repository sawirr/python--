#persona["edad"] = 20              # modifica un valor existente
#persona["profesion"] = "Estudiante"  # agrega una clave nueva


producto = {
    "nombre": "Monitor",
    "cantidad_hz": 200,
    "precio": 209999,
    "stock": 50
}

producto["precio"] = round(209999 * 1.1, 2)
producto["categoria"] = "Monitores" 

print(producto["nombre"])
#print(producto["cantidad_hz"])
#print(producto["precio"])
#print(producto["stock"])
#print(producto["categoria"])

for clave, valor in producto.items():
    print(clave, ":", valor)

if "descuento" in producto:
    print("Tiene descuento")
else:
    print("No tiene descuento")