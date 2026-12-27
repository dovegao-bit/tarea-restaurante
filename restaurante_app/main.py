import sys
sys.path.append('.')

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

mi_restaurante = Restaurante("El Chef")

plato1 = Producto("Picanha", 12.50, "Plato principal")
bebida1 = Producto("Jugo de naranja", 3.00, "Bebida")
postre1 = Producto("Cheesecake de maracuyá", 4.75, "Postre")

cliente1 = Cliente("Edison López", "2150317887", "099 241 7071")
cliente2 = Cliente("Domenica Vega", "0953430444", "0994280446")

mi_restaurante.agregar_producto(plato1)
mi_restaurante.agregar_producto(bebida1)
mi_restaurante.agregar_producto(postre1)

mi_restaurante.agregar_cliente(cliente1)
mi_restaurante.agregar_cliente(cliente2)

print("=====================================")
print("     SISTEMA DE GESTIÓN DE RESTAURANTE")
print("=====================================")

mi_restaurante.mostrar_productos()
mi_restaurante.mostrar_clientes()
