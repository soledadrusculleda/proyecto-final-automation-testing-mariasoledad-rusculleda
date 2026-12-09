# Proyecto Final - Automation Testing

Proyecto final del curso de QA Automatización de Talento Tech. Es un framework de pruebas automatizadas en Python que incluye pruebas de UI sobre [SauceDemo](https://www.saucedemo.com/) con Selenium WebDriver y pruebas de API sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com/) con Requests.

Es la continuación de la pre-entrega: los tests de login, catálogo y carrito se pasaron a Page Object Model y se agregaron checkout, datos externos, API, reportes, capturas, logs y GitHub Actions.

## Tecnologías

- Python
- Pytest
- Selenium WebDriver
- Requests
- pytest-html
- Git y GitHub
- GitHub Actions

## Estructura del proyecto

```text
├── .github/workflows/tests.yml   # GitHub Actions
├── datos/                        # Datos de prueba (CSV y JSON)
│   ├── login.csv
│   ├── productos.json
│   ├── checkout.json
│   └── posts.json
├── pages/                        # Page Object Model
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/                        # Tests de UI
│   ├── test_login.py
│   ├── test_inventario.py
│   ├── test_carrito.py
│   └── test_checkout.py
├── tests_api/                    # Tests de API
│   └── test_api.py
├── utils/
│   ├── driver.py                 # Configuración de Chrome
│   ├── datos.py                  # Lectura de CSV y JSON
│   └── logger.py                 # Logging
├── conftest.py                   # Fixtures y capturas de pantalla
├── pytest.ini
└── requirements.txt
```

## Instalación

Se necesita Python 3 y Google Chrome.

```bash
git clone https://github.com/soledadrusculleda/proyecto-final-automation-testing-mariasoledad-rusculleda.git
cd proyecto-final-automation-testing-mariasoledad-rusculleda

python3 -m venv .venv
source .venv/bin/activate      # en Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

## Ejecución de las pruebas

```bash
# Todas las pruebas
pytest

# Solo UI o solo API
pytest -m ui
pytest -m api

# Un archivo
pytest tests/test_checkout.py
```

## Casos de prueba

### UI - SauceDemo

| Test | Descripción |
|---|---|
| `test_login` | Login con los 3 casos de `login.csv`: usuario válido, usuario bloqueado y clave incorrecta (los dos últimos son negativos) |
| `test_catalogo_muestra_productos` | El catálogo muestra los 6 productos con su precio |
| `test_ordenar_por_precio_menor_a_mayor` | El filtro ordena los productos por precio |
| `test_agregar_producto_al_carrito` | Agrega cada producto de `productos.json` y verifica nombre y precio en el carrito |
| `test_checkout_completo` | Compra completa: carrito, datos del comprador, total y mensaje de confirmación |
| `test_checkout_sin_codigo_postal` | Negativo: no deja continuar si falta el código postal |

### API - JSONPlaceholder

| Test | Método | Descripción |
|---|---|---|
| `test_obtener_post` | GET | Devuelve 200 y el post con sus campos |
| `test_obtener_post_inexistente` | GET | Negativo: devuelve 404 |
| `test_crear_post` | POST | Crea los posts de `posts.json` y devuelve 201 |
| `test_eliminar_post` | DELETE | Devuelve 200 |
| `test_encadenar_usuario_y_posts` | GET | Encadenamiento: obtiene un usuario, con su id busca sus posts y con el id del primer post busca los comentarios |

## Reportes

Cada vez que se ejecuta `pytest` se genera:

- **`reports/report.html`**: el reporte HTML. Se abre en el navegador y muestra cada test con su resultado (passed o failed) y cuánto tardó. Haciendo clic en un test se ve el detalle y, si falló, el error y la captura de pantalla.
- **`reports/screenshots/`**: cuando falla un test de UI se guarda una captura con la fecha, la hora y el nombre del test, por ejemplo `2026-12-09_14-30-15_test_checkout_completo.png`.
- **`logs/suite.log`**: el log con los pasos de cada test (páginas abiertas, productos agregados, requests a la API y errores).

En GitHub Actions el reporte y el log se pueden descargar desde la pestaña **Actions**, entrando a la ejecución y luego a **Artifacts**.

## Autor

**Maria Soledad Rusculleda**

GitHub: [soledadrusculleda](https://github.com/soledadrusculleda)
