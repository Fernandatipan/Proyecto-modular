# Punto de arranque del programa
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Creamos el restaurante
restaurante = Restaurante("El Sabor de Sami")

# Creamos los productos
producto1 = Producto("Sancocho de pescado", 3.50)
producto2 = Producto("Arroz con camarones apanados", 5.00)
producto3 = Producto("Jugo de mora", 1.00)

# Creamos los clientes (datos de ejemplo)
cliente1 = Cliente("Stalyn Jacome", "0000000001")
cliente2 = Cliente("Juliana Pacheco", "0000000002")
cliente3 = Cliente("Liliana Tipan", "0000000003")
cliente4 = Cliente("Christian Pazmiño", "0000000004")
cliente5 = Cliente("Paola Suarez", "0000000005")

# Agregamos los objetos al servicio
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)
restaurante.agregar_cliente(cliente3)
restaurante.agregar_cliente(cliente4)
restaurante.agregar_cliente(cliente5)

# Usamos un metodo para gestionar la informacion
producto1.actualizar_precio(4.00)

# Mostramos la informacion registrada
print(restaurante)
restaurante.mostrar_productos()
restaurante.mostrar_clientes()