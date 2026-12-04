# Mensaje inicial
nombre = "Alex"
print("Hola", nombre)
# Imprime "Hola Alex"

import random
n = random.randint(5, 10)
dia = random.choice(["lunes", "viernes"]) 

print(n)
print(dia)
# n puede ser 5 o 10; dia será uno de los dos textos

for n in range(1, 4):
    print(n)
# Imprime 1,2,3

print(int(7.9), float(3), type("5"))
# Imprime 7 3.0 <class 'str'>

nombre = "Sol"
edad = 16
print(f"Hola {nombre} {edad}")
print("Hola {} {}".format(nombre, edad))
print("Hola %s %d" % (nombre, edad))
# Imprime Hola Sol 16 3 veces

texto = "PYTHON web"
print(texto.lower().replace("web", "3").upper())
# Imprime PYTHON 3

palabra = "banana"
print(palabra.count("a"), palabra.find("na"), palabra[0])
# Imprime 3 2 b

print("A12".isalnum(), "ABC".isalpha(), "123".isdigit(), "ABC".islower(), "ABC".isupper())
# Imprime True True True False True

a = [1, 2] * 2 + [3]
print(a[1:4])
# Imprime [2, 1, 2]

p = {"nombre": "Sol", "edad": 16}
print("edad" in p, p.get("curso", "Sin curso"), len(p))
# Imprime True Sin curso 2

a = {"x": 1}
b = a.copy()
b.update({"x": 2})
a.clear()
print(len(a), b["x"])
# Imprime 0 2

a = float(input("Primera nota: "))
b = float(input("Segunda nota: "))
promedio = (a + b) / 2
if promedio >= 6:
    print("Sobresaliente")
elif promedio >= 4:
    print(f"Aprobado: {promedio}")
else:
    print("Reprobado")
# a = 3.0 b = 5.0 Imprime 4.0

archivo = "Informe FINAL.PY".lower()
partes = archivo.split(" ")
nombre = "_".join(partes)
if nombre.endswith(".py"):
    print(nombre)
else:
    print("Inválido")
# Imprime informe_final.py

nombres = ["Ana", "Luis", "Eva"]
nombres.reverse()
if nombres.index("Ana") == 2:
    print(nombres[0])
else:
    print("Ana")
# Imprime Eva

t = (9, 3, 6)
a = [9, 3, 6]
b = sorted(a)
a.sort(reverse=True)
if sum(t) == 18 and max(t) - min(t) == 6:
    print(b[0], a[0], t[:2])
else:
    print("Error")
# Imprime 3 9 (9, 3)

codigo = "AB12"
if len(codigo) == 4 and codigo.isalnum() and not codigo.isalpha():
    print("Válido")
elif codigo.isdigit() or codigo.islower():
    print("Revisar")
else:
    print("Inválido")
# Imprime Válido

usuarios = {"u1": {"edad": 18, "cursos": ["Python", "Web"]}}
u = usuarios["u1"]
if u["edad"] >= 18 and "Python" in u["cursos"]:
    print(u["cursos"][1])
else:
    print("Sin acceso")
# Imprime Web

stock = {"a": 2, "b": 4, "c": 1}
x = stock.pop("b")
del stock["c"]
if "b" not in stock and x == 4:
    print(len(stock))
else:
    print(0)
# Imprime 1

n = 25
if n > 10:
    print("A")
if n > 20:
    print("B")
elif n > 5:
    print("C")
else:
    print("D")
# Imprime A B

# Preguntas de desarrollo

edad = 18
if edad >= 18:
    print("Mayor de edad")
else:
    print("Menor de edad")
# Cambiamos la sangría y cerramos la condición IF

codigo = "PY2026"
if codigo == "PY2026":
    print("Correcto")
else:
    print("Incorrecto")
# Agregamos un "="

nota = float(input("Nota: "))
if nota >= 4.0:
    print("Aprobado")
else:
    print("Reprobado")
# Agregamos un "Float" para que el valor ingresado sea un decimal

niveles = ("básico", "medio")
if niveles[1] == "avanzado":
    print(niveles)
else:
    print("Error")
# Las tuplas son inmutables

cantidad = 3
if cantidad > 0:
    print("Productos: " + str(cantidad))
else:
    print("Sin productos")
# Como no se pueden sumar STR con INT, lo convertí en STR

# Completar códigos

a = float(input("Nota 1: "))
b = float(input("Nota 2: "))

notas = []
notas.append(a)
notas.append(b)

prom = (notas[0] + notas[1]) / len(notas)

if prom >= 4:
    print("Aprobado")
else:
    print("Reprobado")

# Supongan entradas numéricas válidas. El promedio debe ser al menos 4.0 para aprobar.

archivo = input("Archivo: ").lower()
if archivo.endswith(".py") and len(archivo) >= 3:
    print("Archivo Python")
else:
    print("Archivo inválido")
# Debe aceptar extensiones .PY y .py, pero no un nombre vacío antes de la extensión.

tienda = {"productos": ["pan", "leche", "arroz"]}
p = input("Producto: ").lower()
productos = tienda["productos"]
if p in productos:
    pos = productos.index(p)
    print(f"Posición: {pos}")
else:
    print("No disponible")
# Usamos IA para poder entenderlo

stock = {"pan": 5, "leche": 3}
p = input("Producto: ").lower()
c = input("Cantidad a agregar: ")
if p in stock and c.isdigit():
    cantidad = int(c) 
    actual = stock.get(p)
    stock.update({p: actual + cantidad})
    print(stock[p])
else:
    print("Dato inválido")

# Supongan entradas con caracteres ASCII. Se permite agregar cero unidades.

# DESAFÍOS
# Soliciten el nombre y tres notas decimales. Guarden las notas en una lista. 
# Si alguna está fuera de 1.0 a 7.0 inclusive, informen que los datos no son válidos y no calculen resultados. 
# Si son válidas, calculen el promedio, la nota mayor y la menor. Clasifiquen el promedio sin redondearlo previamente: 
# sobresaliente desde 6.0; aprobado desde 4.0 hasta menos de 6.0; reprobado por debajo de 4.0. Muestren nombre, promedio 
# con dos decimales, mayor, menor y clasificación con f-strings.

# Supongan entradas numéricas decimales ordinarias (no infinitos ni NaN).
# Ejemplo: Sol, 5.0, 6.0, 7.0 → Promedio 6.00; mayor 7.0; menor 5.0; Sobresaliente.
# Prueben también 4.0, 4.0, 4.0 y 0.9, 5.0, 6.0.

nombre = str(input('Ingrese su nombre: '))
notas = []
notas.append(float(input("Ingrese su primera nota: ")))
notas.append(float(input("Ingrese su segunda nota: ")))
notas.append(float(input("Ingrese su tercera nota: ")))
promedio = (notas[0] + notas[1] + notas[2]) / len(notas)

if min(notas) < 1.0 or max(notas) > 7.0:
    if promedio >= 6.0:
        print(f'promedio sobresaliente de {promedio}, la nota mas alta fue {max(notas)}, la menor fue {min(notas)}')
    else:
        print('ingrese valores validos')
elif promedio >= 4.0 and promedio <= 5.9:
    if promedio <= 7.0:
        print(f'aprobado con promedio {promedio}, la nota mas alta fue {max(notas)}, la menor fue {min(notas)}')
    else:
        print('ingrese valores validos')
else:
    if promedio <= 7.0:
        print(f'reprobado con promedio {promedio}, la nota mas alta fue {max(notas)}, la menor fue {min(notas)}')
    else:
        print('ingrese valores validos')

# Creen el catálogo {"cuaderno": 2000, "lapiz": 1000, "mochila": 15000} en pesos chilenos. 
# Soliciten nombre del cliente, producto y cantidad. Usen lower() para normalizar 
# el producto y al menos otro método de strings para el nombre o la cantidad. 
# Verifiquen que el producto exista y que la cantidad sea un entero positivo. 
# Supongan que se ingresan cantidades en formato entero (pueden ser negativas). 
# Si los datos son válidos calculen subtotal y descuento: desde $30.000, 15%; desde
#  $15.000 y menos de $30.000, 10%; por debajo de $15.000, 0%. Muestren cliente, 
# producto, cantidad, subtotal, descuento en pesos y total. Si hay un error, informen
#  el motivo y no calculen la venta.

# Ejemplo: Sol, MOCHILA, 2 → subtotal $30.000; descuento $4.500; total $25.500.
# Prueben mochila x1, cuaderno x2 y un producto inexistente.

catalogo = {"cuaderno": 2000, "lapiz": 1000, "mochila": 15000}
nombre = input("Ingrese su nombre: ").strip().title()
pedido = input("Ingrese el producto deseado: ").strip().lower()
cantidad = int(input("Ingrese la cantidad del producto: "))
if pedido not in catalogo:
    print("Error: el producto ingresado no existe en el catálogo.")
elif cantidad <= 0:
    print("Error: la cantidad debe ser un número entero positivo (mayor a 0).")
else:
    subtotal = catalogo[pedido] * cantidad
    if subtotal >= 30000:
        descuento = int(subtotal * 0.15)
    elif subtotal >= 15000:
        descuento = int(subtotal * 0.10)
    else:
        descuento = 0
    total = subtotal - descuento
    print(f"Cliente: {nombre}")
    print(f"Producto: {pedido} | Cantidad: {cantidad}")
    print(f"Subtotal: ${subtotal}")
    print(f"Descuento: ${descuento}")
    print(f"Total: ${total}")
# me rendi con esto y use ia -_- despues lo estudio (Pardo)

# Soliciten nombre ficticio, edad entera, categoría, inscripción (si/no, sin tilde) y 
# código. Normalicen categoría e inscripción con lower(). Almacenen los datos en un 
# diccionario y definan una tupla con las categorías permitidas: estudiante y expositor. 
# Supongan que el código contiene únicamente caracteres ASCII. El código debe tener exactamente 
# seis caracteres alfanuméricos, e iniciar con dos letras "LV" mayúsculas (pueden usar slicing). 
# El acceso requiere edad entre 15 y 99 inclusive, categoría permitida, inscripción "si" y código 
# válido. Si hay varios problemas, informen el primero según este orden: 
# edad, categoría, inscripción ("no" o valor distinto de "si"), código. Si todo se cumple 
# muestren acceso autorizado y el nombre. Utilicen if/elif/else y operadores lógicos.

# Supongan que la edad ingresada es un entero.
# Ejemplo: Sol, 15, ESTUDIANTE, SI, LV1234 → Acceso autorizado: Sol.
# Prueben una edad de 14, categoría visitante y código LV12-4.

categorias_permitidas = ("estudiante", "expositor")
datos = {
    "nombre": input("Ingrese su nombre: ").strip(),
    "edad": int(input("Ingrese su edad: ")),
    "categoria": input("Ingrese su categoría (estudiante/expositor): ").strip().lower(),
    "inscripcion": input("¿Tiene inscripción? (si/no): ").strip().lower(),
    "codigo": input("Ingrese su código: ").strip(),
}
if datos["edad"] < 15 or datos["edad"] > 99:
    print("Acceso denegado: la edad debe estar entre 15 y 99 años.")
elif datos["categoria"] not in categorias_permitidas:
    print("Acceso denegado: categoría no permitida.")
elif datos["inscripcion"] != "si":
    print("Acceso denegado: debe contar con inscripción ('si').")
elif (
    len(datos["codigo"]) != 6
    or not datos["codigo"].isalnum()
    or datos["codigo"][:2] != "LV"
):
    print("Acceso denegado: el código debe tener 6 caracteres alfanuméricos e iniciar con 'LV'.")
else:
    print(f"Acceso autorizado: {datos['nombre']}.")