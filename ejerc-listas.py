# ejercicio matrices y listas 
def menu():
    print("""
________________Datos de Asistencia________________
1. Agregar producto
2. Agregar lotes de productos
3. Eliminar producto del inventario
4. Eliminar producto más reciente
5. Ordenar productos alfabéticamente
6. Mostrar número total de productos
7. Salir      
___________________________________________________
          
Opción (1,7)? """)
    
def leer_opcion():
    opcion = input()
    while(not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 7):
        print("Error. Opción no válida. Digite un número de 1 a 7.")
        input("Presione cualquier tecla para continuar.....")
        print("\n\n")
        menu()
        opcion = input()
    return int(opcion)

productos_add = []

def agregar_producto():
    producto = input("Ingrese los productos que desea agregar")
    productos_add.append(producto)
    return productos_add



def main():

        while(opcion != 7):
        menu()
        opcion = leer_opcion()
        if opcion == 1:
            agregar_producto()
        elif opcion == 2:
            pass
        elif opcion == 3:
            pass
        elif opcion == 4:
            pass
        elif opcion == 5:
            pass
        elif opcion == 6:
            pass
        elif opcion == 7:
            print("\n\nGracias por usar la calculadora. Adios.")
            input("Presione cualquier tecla para terminar")

main()
    