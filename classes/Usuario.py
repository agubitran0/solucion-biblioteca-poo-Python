class Usuario:
    def __init__(self, nombre, idUsuario):
        self.nombre = nombre
        self.idUsuario = idUsuario
        self.librosPrestados = []

    def agregarLibro(self, libro):
        self.librosPrestados.append(libro)

    def devolverLibro(self, libro):
        if libro in self.librosPrestados:
            self.librosPrestados.remove(libro)
    
    def __str__(self):
        return f"Usuario: {self.nomre} (ID: {self.idUsuario}) | Libros en posesion: {len(self.librosPrestados)}"
    