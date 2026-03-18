def registrar_estudiante():
    nombre = input("Ingrese su nombre: ")
    while True:
        edad = int(input("Ingrese su edad: "))
        if edad < 0:
            print("La edad no puede ser negativa. Por favor, ingrese una edad válida.")
        else:
            print("Edad registrada correctamente.", edad)
            break
    while True:
        nota1 = float(input("Ingrese la primera nota: "))
        if nota1 < 0 or nota1 > 5:
            print("La nota debe estar entre 0 y 5. Por favor, ingrese una nota válida.")
        else:
            print("Nota 1 registrada correctamente.", nota1)
            break
    while True:
        nota2 = float(input("Ingrese la segunda nota: "))
        if nota2 < 0 or nota2 > 5:
            print("La nota debe estar entre 0 y 5. Por favor, ingrese una nota válida.")
        else:
            print("Nota 2 registrada correctamente.", nota2)
            break
    while True:
        nota3 = float(input("Ingrese la tercera nota: "))
        if nota3 < 0 or nota3 > 5:
            print("La nota debe estar entre 0 y 5. Por favor, ingrese una nota válida.")
        else:
            print("Nota 3 registrada correctamente.", nota3)
            break
    return nombre, edad, nota1, nota2, nota3

def calcular_promedio(nota1, nota2, nota3):
    promedio = (nota1 + nota2 + nota3) / 3
    return promedio

def evaluar_estado(promedio):
    if promedio >= 4.0:
        return "Aprobado"
    elif promedio < 4.0 and promedio >= 3.0:
        return "En recuperación"
    else:
        return "Reprobado"

prom = 0
contador = 0 
while True:
    print("bienvenido al sistema de registro de estudiantes")
    print("1. Registrar estudiante")
    print("2. Salir")
    opcion = input("Seleccione una opción: ")
    if opcion == "1":
        nombre, edad, nota1, nota2, nota3 = registrar_estudiante()
        promedio = calcular_promedio(nota1, nota2, nota3)
        estado = evaluar_estado(promedio)
        print(f"El estudiante {nombre} tiene un promedio de {promedio:.2f} y su estado es: {estado}")
        prom = promedio + prom
        contador += 1
    elif opcion == "2":
        if contador > 0:
             print(f"El promedio general de los estudiantes registrados es: {prom / contador:.2f}")
             print(f"El número total de estudiantes registrados es: {contador}")
        else: 
                print("No se han registrado estudiantes.")
        print("Gracias por usar el sistema. ¡Hasta luego!")
        break  
    else:
        print("Opción no válida. Por favor, seleccione una opción válida.")

           
        