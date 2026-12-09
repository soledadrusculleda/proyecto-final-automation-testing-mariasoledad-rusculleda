import pytest

from pages.cart_page import CartPage
from utils.datos import leer_json

PRODUCTOS = leer_json("datos/productos.json")


@pytest.mark.ui
@pytest.mark.parametrize("producto", PRODUCTOS, ids=[p["nombre"] for p in PRODUCTOS])
def test_agregar_producto_al_carrito(usuario_logueado, producto):
    inventario = usuario_logueado
    inventario.obtener_titulo()

    inventario.agregar_al_carrito(producto["nombre"])
    assert inventario.obtener_contador_carrito() == 1

    inventario.ir_al_carrito()
    carrito = CartPage(inventario.driver)
    assert carrito.obtener_productos() == [producto["nombre"]]
    assert carrito.obtener_precios() == [producto["precio"]]
