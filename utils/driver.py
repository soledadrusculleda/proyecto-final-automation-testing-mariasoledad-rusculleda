import os

from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def crear_driver():
    options = Options()

    # En GitHub Actions se ejecuta sin ventana (HEADLESS=1)
    if os.getenv("HEADLESS") == "1":
        options.add_argument("--headless=new")

    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    # Desactiva el aviso de contraseñas de Chrome, que tapa la página
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })

    return webdriver.Chrome(options=options)
