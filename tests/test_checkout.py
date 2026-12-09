import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.datos import leer_json

DATOS = leer_json("datos/checkout.json")


@pytest.mark.ui
def test_checkout_completo(usuario_logueado):
    inventario = usuario_logueado
    inventario.obtener_titulo()
    productos = DATOS["productos"]
    comprador = DATOS["comprador"]

    total_esperado = 0
    for producto in productos:
        total_esperado += inventario.obtener_precio(producto)
        inventario.agregar_al_carrito(producto)

    inventario.ir_al_carrito()
    CartPage(inventario.driver).ir_al_checkout()

    checkout = CheckoutPage(inventario.driver)
    checkout.completar_datos(comprador["nombre"], comprador["apellido"], comprador["codigo_postal"])

    assert checkout.obtener_subtotal() == pytest.approx(total_esperado)

    checkout.finalizar_compra()
    assert checkout.obtener_mensaje_final() == "Thank you for your order!"


@pytest.mark.ui
def test_checkout_sin_codigo_postal(usuario_logueado):
    inventario = usuario_logueado
    inventario.obtener_titulo()
    inventario.agregar_al_carrito("Sauce Labs Onesie")
    inventario.ir_al_carrito()
    CartPage(inventario.driver).ir_al_checkout()

    checkout = CheckoutPage(inventario.driver)
    checkout.completar_datos("Maria", "Rusculleda", "")

    assert checkout.obtener_error() == "Error: Postal Code is required"
