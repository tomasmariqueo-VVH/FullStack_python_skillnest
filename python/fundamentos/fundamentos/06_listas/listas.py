# Listas
# 🎯 Objetivos
# Reconocer la sintaxis de las listas en Python
# Aprender cómo crear y consultar una lista
# Familiarizarse con los métodos integrados de las listas

# Una lista o arreglo (array en inglés), es una estructura de datos que permite guardar un 
# conjunto de valores. Imagina que las listas son cajoneras, en donde cada cajón del mueble guarda 
# cierta información.Para definir una lista colocamos corchetes [ ], y dentro ingresamos los valores 
# separados por comas. Las listas son dinámicas, es decir que podemos agregar o eliminar datos en el 
# momento que necesitemos; también son mutables, es decir que sus elementos pueden ser modificados.

lista_vacia = [] #Listas, array, Matriz
lista_compras = [
    'tomate', 
    'pan', 
    'queso', 
    'jamón'
    ]

# A diferencia de otros lenguajes, las listas en Python pueden tener distintos tipos de datos, 
# cadenas, números, inclusive otras listas o tuplas.

lista_especial = [
    1, 2, ['a', 'b', 'c'], True
    ]

# Otra característica interesante de las listas en Python es que puedes combinarlas y 
# duplicar valores de una manera muy sencilla utilizando los operadores + y *. Si “sumas” dos 
# listas, se creará una nueva lista que contiene todos los valores de ambas listas combinadas. 
# De igual manera, si “multiplicas” una lista por un número entero, copiará todos los valores esa 
# cantidad de veces y creará una nueva lista con todos los valores copiados. 
# Veamos el siguiente ejemplo:

verso1 = ['Dale', 'a', 'tu', 'cuerpo', 'alegria', 'macarena']
verso2 = ['Que', 'tu', 'cuerpo', 'es', 'pa', 'darle', 'alegria', 'y', 'cosa','buena']
verso3 = ['Dale', 'a', 'tu', 'cuerpo', 'alegria', 'macarena']
verso4 = ['Eh', 'macarena', '(¡ay!)']
estrofa1 = verso1 + verso2 + verso3 + verso4

verso5 = ['Macarena', 'tiene', 'un', 'novio', 'que', 'se', 'llama']
verso6 = ['Que', 'se', 'llama', 'de', 'apellido', 'Vitorino']
verso7 = ['Que', 'en', 'la', 'jura', 'de', 'bandera', 'del', 'muchacho']
verso8 = ['Se', 'la', 'dio', 'con', 'dos', 'amigos', '(¡ay!)']
estrofa2 = verso5 + verso6 + verso7 + verso8

verso9 = ['Macarena', 'Macarena', 'Macarena']
verso10 = ['Que', 'te', 'gustan', 'los', 'veranos', 'de', 'Marbella']
verso11 = ['Macarena', 'Macarena', 'Macarena']
verso12 = ['Que', 'te', 'gusta', 'la', 'movida', 'guerrillera', '(¡ay!)']
estrofa3 = verso9 + verso10 + verso11 + verso12

verso13 = ['Macarena', 'sueña', 'con', 'el', 'corte', 'inglés']
verso14 = ['Y', 'se', 'compra', 'los', 'modelos', 'más', 'modernos']
verso15 = ['Le', 'gustaría', 'vivir', 'en', 'Nueva', 'York']
verso16 = ['Y', 'ligar', 'un', 'novio', 'nuevo', '(¡ay!)']
estrofa4 = verso13 + verso14 + verso15 + verso16

cancionMacarena = [
    2 * estrofa1 + 2 * estrofa2 + 2 * estrofa1 + 1 * estrofa3 + 
    2 * estrofa1 + 2 * estrofa4 + 3 * estrofa1 + 1 * estrofa2 + 
    6 * estrofa1
    ]
print(cancionMacarena)
# Si ejecutamos el código anterior, tendríamos algo como esto:

# Ahora a través de la concatenación y multiplicación de listas, escribe la canción "Macarena" completa.


# 🗂️ Acceder a los valores
# Regresando a la analogía de la cajonera, cada cajón está numerado comenzando por el 0. 
# Nuestro primer cajón (índice 0) tiene “pantalones”, el segundo cajón (índice 1) tiene “camisas”, 
# y así por cada cajón. Cada cajón está representado por un número, al cual lo conocemos como índice; 
# este sirve como dirección/posición única que apunta a cada ítem dentro del mueble. Para acceder a ellos 
# lo haremos de la siguiente manera:

cajonera = ["pantalones", "camisetas", "calcetines"]
print(cajonera[0]) #Accedemos al cajón con índice 0. Imprime: "pantalones"
print(cajonera[1]) #Accedemos al cajón con índice 1. Imprime: "camisetas"
print(cajonera[2]) #Accedemos al cajón con índice 2. Imprime: "calcetines"
cajonera[1] = "sueters" #Cambiamos el valor del cajón con índice 1
print(cajonera) #Imprime: ['pantalones', 'sueters', 'calcetines']


# 🧰 Manipular listas
# Como mencionamos anteriormente, las listas son dinámicas, por lo que a través de la función 
# .append() podemos agregar elementos. Esta función agrega un nuevo elemento al final de la lista dada.

cajonera.append("vestidos") #Agregamos "vestidos" al final de la lista
print(cajonera) #Imprime: ['pantalones', 'sueters', 'calcetines', 'vestidos']

# Añadir 4 elementos más a la cajonera
cajonera.append("camisas")
cajonera.append("blusas")
cajonera.append("faldas")
cajonera.append("chaquetas")
print(", ".join(cajonera)) # Imprime: 'pantalones, sueters, calcetines, etc...'

# ✂️ Slicing
# Algo de gran utilidad en Python es algo llamado Slicing o “Troceado”, que nos permite regresar una
# copia de parte de nuestra lista en base a índices específicos. La síntaxis utilizada es: [x:y], donde 'x' 
# es el índice inicial e 'y' el índice final.

lista_grande = [2, 4, 6, 8, 10, 12, 14, 16]
print(lista_grande[3:]) #Imprime:[8, 10, 12, 14, 16]
print(lista_grande[:6]) #Imprime:[2, 4, 6, 8, 10, 12]
print(lista_grande[3:6]) #Imprime:[8, 10, 12]



# 🛠️ Funciones integradas
# Existen múltiples funciones integradas que pueden utilizarse para secuencias todas las secuencias, incluídas tuplas y cadenas. Pero, ¿a qué nos referimos con secuencia? Piensa en una secuencia como cualquier cosa sobre la que podamos recorrer. A continuación te presentamos una función que utilizarás constantemente:

# len(secuencia): Regresa la cantidad de elementos en la secuencia.
vocales = ['a', 'e', 'i', 'o', 'u']
print(len(vocales)) #Imprime: 5


# 📏 Ejemplos de funciones para secuencias
numAleatorios = [2, 20, 5, 33, 1, 67]
# len(secuencia): devuelve la longitud (cantidad de elementos) de una secuencia.
print("Largo de variables es:",len(numAleatorios))
# max(secuencia): devuelve el valor más alto en una secuencia.
print("Número más alto:",max(numAleatorios))
# min(secuencia): devuelve el valor más bajo en una secuencia.
print("Número más bajo:",min(numAleatorios))
# sorted(secuencia): devuelve una secuencia ordenada.
print("Lista ordenada:",sorted(numAleatorios))
# Encuentra más funciones integradas que te pueden ser de utilidad aquí.


# 🧪 Métodos específicos de Listas
# Ya vimos que con el método .append() agregamos elementos al final de nuestra lista, este 
# es un ejemplo de un método integrado para listas. Los métodos que veremos a continuación son 
# únicamente para listas y no podrán ser utilizados para otros tipos de datos. La sintaxis de estos 
# métodos es colocar primero la lista, seguida de un punto y después el método, 
# como por ejemplo:

frozen = ["Elsa", "Anna", "Olaf"]
frozen.pop() #Sintaxis: nombre_lista.funcion()
print(frozen) #Imprime: ['Elsa', 'Anna']
# Algunos métodos comunes para las listas son:

listaPeliculas = ["Real Steel", "JJK0", "Ted"]
# Añade un valor a tu lista
listaPeliculas.append("Megamind")
# Elimina un valor de la lista
listaPeliculas.pop()
print(listaPeliculas)

# list.append(valor): añade un valor al final de la lista.
# list.pop(índice): elimina un valor en la posición dada. 
# Si no se pasa ningún parámetro, se eliminará el último valor en la lista.
# list.index(valor): devuelve el índice (posición) 
# del valor dado si existe en la lista y genera un error si no existe.
# list.reverse(): invierte el orden de los elementos, en su lugar.*
# list.sort(): ordena los elementos de menor a mayor, o alfabéticamente para cadenas.
# Existen muchísimos métodos más, te invitamos a leer la documentación para aprender más sobre ellos aquí.