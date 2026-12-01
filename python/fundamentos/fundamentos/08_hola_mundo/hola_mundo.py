# hola_mundo.py (Versión SIN respuestas)


# 1. Imprime "Hola, mundo"
#    Reemplaza el comentario con el código necesario para que, al ejecutar,
#    aparezca en pantalla la frase "Hola, mundo".
#    Ejemplo de uso: print("Mensaje")
# ---------------------------------------------------------------
print("Hola, mundo.")


# 2. Imprime "Hola, Valeria" con el nombre en una variable
#    a) Concatenación usando comas
#    b) Concatenación usando +
# ---------------------------------------------------------------
nombre = "Valeria"


# a) Usando comas
print("Hola,", nombre)


# b) Usando +
print("Hola," + nombre)


# 3. Imprime "Hola 156!" con el número en una variable
#    a) Usando comas
#    b) Usando + (esto podría dar error si no conviertes el número a str)
# ---------------------------------------------------------------
numero = 156

# a) Usando comas
print("Hola", numero)


# b) Usando +
print("Hola" +' '+ str(numero))
# BONUS: Corrige el error con conversión de tipos si aparece.


# 4. Imprime "Me encanta comer X e Y" con dos de tus comidas favoritas
#    a) Usando .format()
#    b) Usando f-strings
# ---------------------------------------------------------------
comida1 = "Pizza"
comida2 = "Hamburguesa"


# a) Con .format()
print("Me encanta comer {} e {}".format(comida1, comida2))

# b) Con f-string
print(f"Me encanta comer {comida1.upper()} e {comida2.lower()}")


# Desafío bonus: Usa al menos un método de cadena adicional.
# Ejemplo: .upper(), .lower(), .replace(), etc.
# ---------------------------------------------------------------
# (tu código aquí)

#Desafío extra:
# Crear una lista con las letras separadas de la palabra "Parangaricutirimicuaro"
# Crear 4 variables con palabras utilizando las letras de esta lista. (Utilizando posiciones). 
# Uniendola en una frase final.

lista = ["p","a","r","a","n","g","a","r","i","c","u","t","i","r","i","m","i","c","u","a","r","o"]
palabra1 = lista[0].upper() + lista[21] + lista[2] + lista[11] + lista[21] + lista[4]
palabra2 = lista[0].upper() + lista[1] + lista[4]
palabra3 = lista[11].upper() + lista[21] + lista[15] + lista[1] + lista[2]
palabra4 = lista[9].upper() + lista[21] + lista[15] + lista[10] + lista[4]
print(f"Fuí a {palabra3} mis llaves para comprar {palabra2} pero ví que se cayó el {palabra1}, algo {palabra4}")