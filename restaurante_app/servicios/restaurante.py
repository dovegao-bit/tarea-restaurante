from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self, nombre_restaurante):
        self.nombre_restaurante = nombre_restaurante
        self.lista_productos = []
        self.lista_clientes = []

    def agregar_producto(self, producto):
        self.lista_productos.append(producto)

    def agregar_cliente(self, cliente):
        self.lista_clientes.append(cliente)

    def mostrar_productos(self):
        print("\n📋 Lista de productos:")
        for p in self.lista_productos:
            print(p)

    def mostrar_clientes(self):
        print("\n👤 Lista de clientes:")
        for c in self.lista_clientes:
            print(c)
