from classes.Libro import Libro
from classes.Usuario import Usuario


class Biblioteca:
    def __init__(self):
        self.libros = {}
        self.usuarios = {}
    
    def registrarLibro( self, titulo, autor, isbn):
        if isbn in self.libros:
            print(f"El libro con ISBN {isbn} ya está registrado.")
        else:
            nuevoLibro = Libro(titulo, autor, isbn)
            self.libros[isbn] = nuevoLibro
            print(f"Libro '{titulo}' registrado exitosamente.")

    def registrarUsuario(self, nombre, idUsuario):
        if idUsuario in self.usuarios:
            print(f"El usuario con ID {idUsuario} ya está registrado.")
        else:
            nuevoUsuario = Usuario(nombre, idUsuario)
            self.usuarios[idUsuario] = nuevoUsuario
            print(f"Usuario '{nombre}' registrado exitosamente.")

    def prestarLibro(self, isbn, idUsuario):
        if isbn not in self.libros:
            print("Error: el libro no existe en el catálogo.")
            return 
        if idUsuario not in self.usuarios:
            print("Error: el usuario no está registrado.")
            return
        
        libro = self.libros[isbn]
        usuario = self.usuarios[idUsuario]  

        if libro.disponible:
            libro.prestar()
            usuario.agregarLibro(libro)
            print(f"Libro '{libro.titulo}' prestado a {usuario.nombre}.")
        else:
            print(f"Lo siento, el libro '{libro.titulo}' no está disponible en este momento.")

    def devolverLibro(self, isbn, idUsuario):
        if isbn not in self.libros or idUsuario not in self.usuarios:
            print("Error: libro o usuario no encontrado.")
            return
        
        libro = self.libros[isbn]
        usuario = self.usuarios[idUsuario]

        if libro in usuario.librosPrestados:
            libro.devolver()
            usuario.devolverLibro(libro)
            print(f"Libro '{libro.titulo}' devuelto por {usuario.nombre}.")
        else:
            print(f"Error: el libro '{libro.titulo}' no está prestado a {usuario.nombre}.")

    def mostrarCatalogo(self):
        print("\n -- Catálogo de la biblioteca --")
        if not self.libros:
            print("No hay libros registrados.")
        else:
            for libro in self.libros.values():
                print(libro)
        print("----------------------------")
    
    def mostrarusuarios(self):
        print("\n -- Usuarios registrados --")
        if not self.usuarios:
            print("No hay usuarios registrados.")
        else:
            for usuario in self.usuarios.values():
                print(usuario)
        print("----------------------------")