# Proyecto Final - Automation Testing

## Descripción

Proyecto final del curso de QA Automatización de Talento Tech.

Es un conjunto de pruebas automatizadas hecho en Python. Prueba la tienda de [SauceDemo](https://www.saucedemo.com/) con **Selenium WebDriver** (pruebas de interfaz) y la API de [JSONPlaceholder](https://jsonplaceholder.typicode.com/) con **Requests** (pruebas de API).

Las páginas de la tienda están organizadas con el patrón **Page Object Model**. Los datos de prueba se leen desde archivos CSV y JSON. Cada ejecución genera un reporte HTML, un log y capturas de pantalla de los tests que fallan.

## Tecnologías utilizadas

- Python
- Pytest
- Selenium WebDriver
- Requests
- pytest-html
- Git y GitHub
- GitHub Actions

## Estructura del proyecto

```text
.
├── .github/workflows/
│   └── tests.yml
├── datos/
│   ├── login.csv
│   ├── productos.json
│   ├── checkout.json
│   └── posts.json
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── test_login.py
│   ├── test_inventario.py
│   ├── test_carrito.py
│   └── test_checkout.py
├── tests_api/
│   └── test_api.py
├── utils/
│   ├── driver.py
│   ├── datos.py
│   └── logger.py
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

- **datos/**: archivos CSV y JSON con los datos que usan los tests.
- **pages/**: una clase por cada página de SauceDemo (login, productos, carrito y checkout) con sus botones y acciones.
- **tests/**: pruebas de interfaz.
- **tests_api/**: pruebas de API.
- **utils/**: configuración de Chrome, lectura de los archivos de datos y logs.
- **conftest.py**: abre y cierra el navegador en cada test y guarda una captura cuando un test falla.
- **pytest.ini**: configuración de pytest y del reporte HTML.
- **.github/workflows/**: configuración de GitHub Actions.

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/soledadrusculleda/proyecto-final-automation-testing-mariasoledad-rusculleda.git
cd proyecto-final-automation-testing-mariasoledad-rusculleda
```

### 2. Crear un entorno virtual

```bash
python3 -m venv .venv
```

### 3. Activar el entorno virtual

**macOS / Linux:**

```bash
source .venv/bin/activate
```

**Windows:**

```powershell
.venv\Scripts\activate
```

### 4. Instalar las dependencias

```bash
pip install -r requirements.txt
```

También hay que tener instalado Google Chrome.

## Ejecución de las pruebas

**Ejecutar todas las pruebas:**

```bash
pytest
```

**Ejecutar solo las pruebas de interfaz:**

```bash
pytest -m ui
```

**Ejecutar solo las pruebas de API:**

```bash
pytest -m api
```

El reporte HTML se genera solo, cada vez que se ejecuta `pytest`.

## Qué se prueba

**Interfaz (SauceDemo):**

- Login con usuario válido, usuario bloqueado y contraseña incorrecta.
- El catálogo muestra los productos con su precio.
- Ordenar los productos por precio.
- Agregar productos al carrito.
- Compra completa hasta el mensaje "Thank you for your order!".
- Compra sin código postal (muestra un error).

**API (JSONPlaceholder):**

- GET de un post.
- GET de un post que no existe (devuelve 404).
- POST para crear un post.
- DELETE para borrar un post.
- Encadenamiento: con un usuario se buscan sus posts, y con el primer post se buscan sus comentarios.

## Reportes

- **Reporte HTML** (`reports/report.html`): se abre con el navegador. Arriba muestra cuántos tests pasaron y cuántos fallaron. Abajo aparece cada test con su resultado y su duración. Si un test falló, al hacer clic se ve el error y la captura de pantalla.
- **Capturas de pantalla** (`reports/screenshots/`): se guardan solo cuando falla un test de interfaz. El nombre tiene la fecha, la hora y el nombre del test.
- **Log** (`logs/suite.log`): registra paso a paso lo que hizo cada test. Sirve para ver en qué paso falló.

Si todos los tests aparecen como **passed**, la aplicación funciona como se espera. Si alguno aparece como **failed**, el reporte y la captura muestran qué falló.

## GitHub Actions

Cada vez que se sube un cambio a la rama `main`, GitHub Actions:

1. Descarga el proyecto.
2. Instala Python y las dependencias.
3. Ejecuta todas las pruebas.
4. Guarda el reporte y el log.

Los resultados se ven en la pestaña **Actions** del repositorio. El reporte y el log se pueden descargar desde **Artifacts**.

---

**Autor:** Maria Soledad Rusculleda

**GitHub:** [soledadrusculleda](https://github.com/soledadrusculleda)
