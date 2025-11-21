# Gestionar varios productos en el inventario mediante un menú interactivo.
# Organizar registros, validar datos y obtener estadísticas básicas de forma sencilla.
# Aplicar estructuras condicionales (if/elif/else) y bucles (while y for) en Python, utilizando listas y diccionarios para almacenar productos, validar entradas y calcular estadísticas del inventario.
#
# Descripción de las tareas
# TASK 1
# 1. Validación de datos con condicionales:
# Crea un menú que pregunte al usuario qué acción desea realizar:
# Agregar producto
# Mostrar inventario
# Calcular estadísticas
# Salir
# Usa condicionales if, elif y else para procesar la opción elegida.
# Si el usuario ingresa una opción inválida, muestra un mensaje de error y pide nuevamente la entrada.
# TASK 2
# 2. Implementar un bucle para múltiples registros:
# Envuelve el menú en un bucle while que continúe ejecutándose hasta que el usuario elija salir.
# Permite agregar varios productos seguidos (nombre, precio y cantidad).
# Cada producto debe almacenarse como un diccionario dentro de una lista llamada inventario.
# producto = {"nombre": "Lápiz", "precio": 500, "cantidad": 3}
# inventario.append(producto)
# TASK 3
# 3. Mostrar todos los productos del inventario:
# Implementa una opción en el menú que recorra el inventario con un bucle for.
# Muestra todos los productos en un formato claro:
# Producto: Lápiz | Precio: 500 | Cantidad: 3
# Si el inventario está vacío, muestra un mensaje que lo indique.
# TASK 4
# 4. Calcular estadísticas básicas:
# Implementa en el menú una opción para calcular:
# El valor total del inventario (sumatoria de precio × cantidad).
# La cantidad total de productos registrados.
# Muestra los resultados usando print() de manera clara.
# TASK 5
# 5. Documentación y limpieza del código:
# Comenta el código explicando la funcionalidad de cada sección (menú, bucle, validación, estadísticas).
# Estructura el código en funciones simples:
# agregar_producto()
# mostrar_inventario()
# calcular_estadisticas()
# Deja un comentario final resumiendo el objetivo de la semana.
#
# Criterios de aceptación
# El sistema debe mostrar siempre el menú principal hasta que el usuario seleccione salir.
# Los productos deben almacenarse en una lista de diccionarios.
# El menú debe manejar opciones inválidas sin cerrar el programa.
# Se debe calcular y mostrar correctamente el valor total del inventario y el número total de productos.
# El código debe estar modularizado en funciones, comentado y legible.

# TASK 1
# Menu
# inventario = [{"nombre":"lapiz", "precio": 500, "cantidad": 3}]

#  Control de flujo y manejo de listas en el inventario
#<============================================================>
# Creo una variable global para almacenar los datos recividos o ingresar datos por defecto al programa.
inventario = []
# Creo un bucle while y dentro genero el menu principal que se le mostrara al usuario, usando el print() vacios y con algunos simbolos para darle una mejor vista del menu al usuario. Pido al usuario elejir una opcion con "input(""Ingrese una opcion: "")" que guardo en una variable par luego validar.
while True:
    print("")
    print("")
    print("*******************************************")
    print("Elija una opcion Usando (1, 2, 3, 4.)")
    print("1.Agregar producto")
    print("2.Mostrar inventario")
    print("3.Calcular estadísticas")
    print("4.Salir")
    print("*******************************************")
    print("")
    print("<===========================>")
    opcion = input("Ingrese una opcion: ")
    print("<===========================>")
# Genero las condiciones (if, elif, else) para validar la opcion ingresada por el usuario y ejecutar las funcionalidades de dichas condiciones.
    if opcion == "1":
# Genero otro bucle que solo se ejecutara en la opcion 1. Me permitira crear productos varias veces sin salir al menu principal. 
# Creo una varible desicion para usar como metodo para salir de la opcion 1 y volver al menu principal.
        desicion = "s"
        while True:
            if desicion == "s":
# Uso el try-except para validar los datos ingresados por el usuario y evitar exenciones
                try:
# Pido los datos al usuario 
                    nombre = input("Ingrese nombre del producto: ")
                    precio = float(input("Ingrese precio del producto: "))
                    cantidad = int(input("Ingrese cantidad: "))
# Creo una variable para guardar los datos ingresados por el usuario en forma de dicdionario
                    nuevoProducto = {
                        "nombre":nombre,
                        "precio":precio,
                        "cantidad":cantidad
                        }
# Uso el metodo append para guardar el diccionario con los nuevos productos en la lista del inventario
                    inventario.append(nuevoProducto)
                    print("--------------------")
                    print("Se agrego un nuevo producto con exito")
                    desicion = input("Desea continuar agregando productos (s/n): ")
                except ValueError:
                    print("Error Dato invalido")
            else:
                break
    elif opcion == "2":
# Valido que si hay datos en la lista del inventario le muestre al usuario los productos
      if len(inventario) > -1:
            print("")
            print("--------------------")
            print(f"Productos: ")
# Para mostrar los Productos genere un for dentro de otro fo. El primer for me recorre la lista de productos y me crea un dicionario.
# en el segundo for recorro el diccionario con 
            for i in inventario:
                dic_de_productos = i
                print("--------------------")
                for clave, valor in dic_de_productos.items():
                    print(f"{clave} : {valor}")
      else:
            print("--------------------")
            print("Inventario vacio")
    elif opcion == "3":
        cantidad_productos = 0
        for i in inventario:
            dic_de_productos = i
            cantidad_productos += dic_de_productos.get("cantidad") 
            total_x_producto = dic_de_productos.get("precio") * dic_de_productos.get("cantidad")
            total_inventario = total_x_producto + total_x_producto
        print("")
        print("Estadísticas básicas: ")
        print("------------------------------------------")
        print(f"Cantidad total de productos: {cantidad_productos}")
        print(f"Valor total del inventario: {total_inventario}")    
        print("------------------------------------------")
    elif opcion == "4":
        print("")
        print("App cerrada")
        break
    else:
        print("")
        print("Error opcion invalida")
        print("Vuelve a intentarlo")