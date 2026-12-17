# Clase que representa un producto del restaurante
class Producto:
    # Constructor: guarda los datos de cada producto
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    # Metodo para cambiar el precio
    def actualizar_precio(self, nuevo_precio):
        self.precio = nuevo_precio

    # Muestra el objeto como texto
    def __str__(self):
        return f"Producto: {self.nombre} - Precio: ${self.precio:.2f}"
    