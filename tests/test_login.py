import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.datos import leer_csv

CASOS_LOGIN = leer_csv("datos/login.csv")


@pytest.mark.ui
@pytest.mark.parametrize("caso", CASOS_LOGIN, ids=[c["caso"] for c in CASOS_LOGIN])
def test_login(driver, caso):
    login = LoginPage(driver)
    login.abrir()
    login.login(caso["usuario"], caso["clave"])

    if caso["debe_funcionar"] == "true":
        assert InventoryPage(driver).obtener_titulo() == "Products"
    else:
        assert login.obtener_error() == caso["mensaje"]
