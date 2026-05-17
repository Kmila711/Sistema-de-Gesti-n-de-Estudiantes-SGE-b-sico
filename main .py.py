"""
Sistema de Gestión de Estudiantes (SGE)
Descripción: Aplicación por consola para gestionar estudiantes.
Demuestra el uso de estructuras de control, variables especiales y manejo de errores.
"""

# Lista dinámica para almacenar estudiantes (cada estudiante será un diccionario)
lista_estudiantes = []

# Variables especiales globales
conteo_estudiantes = 0  # CONTADOR
salir = False           # BANDERA principal

# Estructura de repetición condicionada al comienzo
while not salir:
    print("\n╔════════════════════════════════════════╗")
    print("║   SISTEMA DE GESTIÓN DE ESTUDIANTES    ║")
    print("╚════════════════════════════════════════╝")
    print("1. Agregar nuevo estudiante")
    print("2. Mostrar lista de estudiantes (ASCENDENTE)")
    print("3. Mostrar lista de estudiantes (DESCENDENTE)")
    print("4. Buscar estudiante por ID")
    print("5. Salir del sistema")
    print("─" * 40)
    
    opcion = input("Seleccione una opción (1-5): ")
    
    # Estructura de decisión múltiple (Python 3.10+)
    match opcion:
        case "1":
            print("\n========== AGREGAR ESTUDIANTE ==========")
            try:
                id_est = int(input("Ingrese ID del estudiante: "))
                
                # Variable especial: BANDERA
                id_duplicado = False
                
                # Estructura iterativa para buscar duplicados
                for est in lista_estudiantes:
                    if est["id"] == id_est:
                        id_duplicado = True
                        break
                
                # Estructura de decisión simple
                if id_duplicado:
                    print("❌ Error: Ya existe un estudiante con ese ID")
                else:
                    nombre = input("Ingrese nombre del estudiante: ")
                    if nombre.strip() == "":
                        print("❌ Error: El nombre no puede estar vacío")
                    else:
                        edad = int(input("Ingrese edad del estudiante: "))
                        if edad <= 0 or edad > 120:
                            print("❌ Error: Ingrese una edad válida (1-120)")
                        else:
                            # Guardar en la estructura de datos simple (Diccionario dentro de Lista)
                            nuevo_estudiante = {"id": id_est, "nombre": nombre, "edad": edad}
                            lista_estudiantes.append(nuevo_estudiante)
                            
                            # Variable especial: CONTADOR
                            conteo_estudiantes += 1
                            print("✅ Estudiante agregado exitosamente")
                            print(f"Total de estudiantes: {conteo_estudiantes}")
                            
            except ValueError:
                print("❌ Error: Debe ingresar números válidos para ID y Edad")

        case "2":
            print("\n========== LISTA DE ESTUDIANTES (ASCENDENTE) ==========")
            if conteo_estudiantes == 0:
                print("⚠️ No hay estudiantes registrados")
            else:
                # Variable especial: SUMATORIA
                suma_edades = 0
                
                # Estructura de repetición (FOR IN)
                for est in lista_estudiantes:
                    print(f"• ID: {est['id']} | Nombre: {est['nombre']} | Edad: {est['edad']}")
                    suma_edades += est["edad"]
                
                promedio = suma_edades / conteo_estudiantes
                print("\n--- ESTADÍSTICAS ---")
                print(f"Promedio de edad: {promedio:.2f} años")

        case "3":
            print("\n========== LISTA DE ESTUDIANTES (DESCENDENTE) ==========")
            if conteo_estudiantes == 0:
                print("⚠️ No hay estudiantes registrados")
            else:
                # Estructura de repetición descendente manual (Control de índices)
                for i in range(conteo_estudiantes - 1, -1, -1):
                    est = lista_estudiantes[i]
                    print(f"• ID: {est['id']} | Nombre: {est['nombre']} | Edad: {est['edad']}")

        case "4":
            print("\n========== BUSCAR ESTUDIANTE ==========")
            try:
                id_buscar = int(input("Ingrese el ID a buscar: "))
                
                # Variable especial: BANDERA
                encontrado = False
                
                for est in lista_estudiantes:
                    if est["id"] == id_buscar:
                        print("✅ Estudiante encontrado:")
                        print(f"   ID: {est['id']} | Nombre: {est['nombre']} | Edad: {est['edad']}")
                        encontrado = True
                        break
                
                if not encontrado:
                    print(f"❌ No se encontró estudiante con ID: {id_buscar}")
                    
            except ValueError:
                print("❌ Error: Ingrese un número válido")

        case "5":
            # Cambiamos la bandera para romper el ciclo WHILE
            salir = True
            print("\n✅ ¡Gracias por usar el SGE! Hasta luego.")

        case _:
            print("❌ Opción no válida. Intente de nuevo.")