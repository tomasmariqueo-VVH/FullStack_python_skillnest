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