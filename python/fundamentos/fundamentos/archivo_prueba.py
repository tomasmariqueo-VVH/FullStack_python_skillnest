# 2. Verificador de Edad y Acceso
# Pide al usuario su año de nacimiento. Calcula su edad y muestra si es mayor de edad (18+). 
# Si tiene menos de 18, indica cuántos años le faltan para la mayoría de edad.

fechaNacimiento = int(input("Ingrese su año de nacimiento: "))
edad = 2026 - fechaNacimiento
edadFaltante = 18 - edad
if edad >= 18:
    print(f"La edad es de {edad}, aprovado.")
else:
    print(f"La edad es de {edad}, faltan {edadFaltante} años para los 18.")