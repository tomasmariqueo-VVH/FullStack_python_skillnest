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