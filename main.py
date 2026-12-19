# Importaciones de los modelos y del servicio principal.
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # 1. Crear los objetos del restaurante, los productos y los clientes.
    restaurante = Restaurante("Brisa de Olón")

    ceviche = Producto("Ceviche de camarón", "Plato fuerte", 8.50)
    arroz = Producto("Arroz marinero", "Plato fuerte", 9.75)
    limonada = Producto("Limonada natural", "Bebida", 2.25)

    ana = Cliente("Ana Torres", 1)
    mateo = Cliente("Mateo Ruiz", 2)

    # 2. Registrar los objetos en el servicio principal.
    restaurante.registrar_producto(ceviche)
    restaurante.registrar_producto(arroz)
    restaurante.registrar_producto(limonada)

    restaurante.registrar_cliente(ana)
    restaurante.registrar_cliente(mateo)

    # 3. Registrar consumos de ejemplo para demostrar el funcionamiento.
    restaurante.registrar_pedido(ana, ceviche, 1)
    restaurante.registrar_pedido(ana, limonada, 2)
    restaurante.registrar_pedido(mateo, arroz, 1)
    restaurante.registrar_pedido(mateo, limonada, 1)

    # 4. Mostrar los registros y los totales de los pedidos en consola.
    print("=== SISTEMA DE GESTIÓN DE RESTAURANTE ===")
    print(restaurante)

    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()
    restaurante.mostrar_pedidos()


# Punto de entrada: ejecuta la demostración al iniciar main.py.
if __name__ == "__main__":
    main()
