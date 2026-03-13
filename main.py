from classes.Biblioteca import Biblioteca
# from classes.Libro import Libro 
# from classes.Usuario import Usuario 


def menu():
    biblioteca= Biblioteca()
    
    biblioteca.registrarLibro("Cien Años de Soledad", "Gabriel García Márquez", "978-3-16-148410-0")
    biblioteca.registrarUsuario("Juan Pérez", "U001")

    while True:
        print("\n--- Menú de la Biblioteca ---")
        print("1. Registrar nuevo libro")
        print("2. Registrar nuevo usuario")
        print("3. Prestar libro")
        print("4. Devolver libro")
        print("5. Mostrar catálogo")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            titulo = input("Título del libro: ")
            autor = input("Autor del libro: ")
            isbn = input("ISBN del libro: ")
            biblioteca.registrarLibro(titulo, autor, isbn)

        elif opcion == "2":
            nombre = input("Nombre del usuario: ")
            idUsuario = input("ID del usuario: ")
            biblioteca.registrarUsuario(nombre, idUsuario)

        elif opcion == "3":
            isbn = input("ISBN del libro a prestar: ")
            idUsuario = input("ID del usuario que recibe el libro: ")
            biblioteca.prestarLibro(isbn, idUsuario)

        elif opcion == "4":
            isbn = input("ISBN del libro a devolver: ")
            idUsuario = input("ID del usuario que devuelve el libro: ")
            biblioteca.devolverLibro(isbn, idUsuario)

        elif opcion == "5":
            biblioteca.mostrarCatalogo()

        elif opcion == "6":
            print("¡Gracias por usar la biblioteca! ¡Hasta luego!")
            break

        else:
            print("Opción no válida. Por favor, intente nuevamente.")
    
if __name__ == "__main__":
    menu()