import pytest

from pages.cart_page import CartPage


@pytest.mark.ui
def test_agregar_producto_al_carrito(usuario_logueado):
    inventario = usuario_logueado
    inventario.obtener_titulo()
    producto = "Sauce Labs Backpack"

    inventario.agregar_al_carrito(producto)
    assert inventario.obtener_contador_carrito() == 1

    inventario.ir_al_carrito()
    assert CartPage(inventario.driver).obtener_productos() == [producto]
