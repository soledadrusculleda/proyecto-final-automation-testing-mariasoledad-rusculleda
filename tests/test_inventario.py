import pytest


@pytest.mark.ui
def test_catalogo_muestra_productos(usuario_logueado):
    inventario = usuario_logueado

    assert inventario.obtener_titulo() == "Products"

    nombres = inventario.obtener_nombres()
    precios = inventario.obtener_precios()

    assert len(nombres) == 6
    assert len(precios) == 6
    assert all(precio > 0 for precio in precios)


@pytest.mark.ui
def test_ordenar_por_precio_menor_a_mayor(usuario_logueado):
    inventario = usuario_logueado
    inventario.obtener_titulo()

    inventario.ordenar_por("lohi")
    precios = inventario.obtener_precios()

    assert precios == sorted(precios)
