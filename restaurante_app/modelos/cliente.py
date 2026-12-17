# Clase que representa a un cliente del restaurante
class Cliente:
    # Constructor: guarda los datos de cada cliente
    def __init__(self, nombre, cedula):
        self.nombre = nombre
        self.cedula = cedula

    # Metodo para cambiar el nombre (por si se registro mal)
    def actualizar_nombre(self, nuevo_nombre):
        self.nombre = nuevo_nombre

    # Muestra el objeto como texto
    def __str__(self):
        return f"Cliente: {self.nombre} - Cedula: {self.cedula}"
    