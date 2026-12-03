# Condicionales
# IF - ELSE

# Incluir la variable num en el print con interporlación
num = int(input("Ingrese un número: ")) # tipo INT
if num >= 20:
    print(f"El número mayor a 20 es: {num}")
else:
    print(f"El número menor o igual a 20 es: {num}")
'''
La variable num es menor a 20, por lo que el bloque de código de else será ejecutado.
Es decir que vamos a imprimir "Número menor a 20"
'''
# CONDICIÓN IF - ELIF - ELSE
# Clasificaciones:
# Ingresar una clasificación y comprobar si es:
# Sobresaliente > 6
# Aprovado > 4
# Reprovado < 4

nota = float(input("Ingrese su nota: "))
if nota <= 7.0 and nota >= 6.0:
    print("Sobresaliente!")
elif nota <= 6.0 and nota >= 4.0:
    print("Aprovado")
elif nota < 4.0 and nota >= 1.0:
    print("Reprovado")
else:
    print("Ingrese un valor válido")
'''
A pesar de que num es mayor que 50 y 100, la primera condicional que se cumpla es la única que se ejecutará.
Es por eso que solo imprimirá: "Número mayor a 50"
'''

if num < 60:
    print("Número menor a 50")

#No se cumple con la condicional, por lo que no se ejecuta el bloque de código