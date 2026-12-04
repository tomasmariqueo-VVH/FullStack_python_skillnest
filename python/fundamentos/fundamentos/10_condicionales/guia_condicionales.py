# 2. Verificador de Edad y Acceso
# Pide al usuario su año de nacimiento. Calcula su edad y muestra si es mayor de edad (18+). 
# Si tiene menos de 18, indica cuántos años le faltan para la mayoría de edad.

fechaNacimiento = int(input("Ingrese su año de nacimiento: "))
edad = 2026 - fechaNacimiento
edadFaltante = 18 - edad
if edad >= 18:
    print(f"La edad es de {edad} años, aprovado.")
else:
    print(f"La edad es de {edad} años, faltan {edadFaltante} años para los 18.")

# 3. Calculadora de Descuentos
# Solicita el precio de un producto y la cantidad comprada. 
# Si el total supera los $100, aplica un 15% de descuento. 
# Muestra el subtotal, el descuento aplicado y el total final.

cantidad = int(input("Ingrese la cantidad: "))
precio = 20
subtotal = cantidad * precio
descuento = int(subtotal * 0.15)
total = subtotal - descuento

if subtotal >= 100:
    print(f"""El subtotal es de: {subtotal} pesos, el descuento aplicado es de: 
    {descuento}% y el total final es: {total}""")
else:
    print(f"""El total es de: {subtotal}""")

# 9. Registro de Nombres
# Crea un arreglo vacío. Pide al usuario que ingrese 5 nombres. 
# Guárdalos en el arreglo y, al final, imprímelos en orden inverso al que fueron ingresados.

nombres = []
nombres.append((input("Ingrese un nombre: ")))
nombres.append((input("Ingrese un nombre: ")))
nombres.append((input("Ingrese un nombre: ")))
nombres.append((input("Ingrese un nombre: ")))
nombres.append((input("Ingrese un nombre: ")))
nombres.reverse()
print(nombres)