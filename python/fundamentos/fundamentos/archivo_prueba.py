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