import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.ui
def test_login_exitoso(driver):
    login = LoginPage(driver)
    login.abrir()
    login.login("standard_user", "secret_sauce")

    assert InventoryPage(driver).obtener_titulo() == "Products"


@pytest.mark.ui
def test_login_usuario_bloqueado(driver):
    login = LoginPage(driver)
    login.abrir()
    login.login("locked_out_user", "secret_sauce")

    assert login.obtener_error() == "Epic sadface: Sorry, this user has been locked out."
