# Importamos las clases de la carpeta modelos
from modelos.producto import Producto
from modelos.cliente import Cliente


# Clase que gestiona las operaciones del restaurante
class Restaurante:
    # Constructor: nombre del restaurante y listas vacias
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    # Agrega un producto a la lista
    def agregar_producto(self, producto: Producto):
        self.productos.append(producto)

    # Agrega un cliente a la lista
    def agregar_cliente(self, cliente: Cliente):
        self.clientes.append(cliente)

    # Muestra todos los productos registrados
    def mostrar_productos(self):
        print("\n--- Productos ---")
        for producto in self.productos:
            print(producto)

    # Muestra todos los clientes registrados
    def mostrar_clientes(self):
        print("\n--- Clientes ---")
        for cliente in self.clientes:
            print(cliente)

    # Muestra el nombre del restaurante como texto
    def __str__(self):
        return f"Restaurante: {self.nombre}"