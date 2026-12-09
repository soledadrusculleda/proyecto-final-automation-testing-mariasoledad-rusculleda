import pytest
import requests

from utils.datos import leer_json
from utils.logger import logger

BASE_URL = "https://jsonplaceholder.typicode.com"
POSTS_NUEVOS = leer_json("datos/posts.json")


@pytest.mark.api
def test_obtener_post():
    logger.info("GET /posts/1")
    response = requests.get(f"{BASE_URL}/posts/1")

    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]

    post = response.json()
    assert post["id"] == 1
    assert "title" in post
    assert "body" in post
    assert "userId" in post


@pytest.mark.api
def test_obtener_post_inexistente():
    logger.info("GET /posts/9999")
    response = requests.get(f"{BASE_URL}/posts/9999")

    assert response.status_code == 404
    assert response.json() == {}


@pytest.mark.api
@pytest.mark.parametrize("nuevo_post", POSTS_NUEVOS, ids=[p["title"] for p in POSTS_NUEVOS])
def test_crear_post(nuevo_post):
    logger.info("POST /posts con %s", nuevo_post)
    response = requests.post(f"{BASE_URL}/posts", json=nuevo_post)

    assert response.status_code == 201

    creado = response.json()
    assert creado["title"] == nuevo_post["title"]
    assert creado["body"] == nuevo_post["body"]
    assert creado["userId"] == nuevo_post["userId"]
    assert "id" in creado


@pytest.mark.api
def test_eliminar_post():
    logger.info("DELETE /posts/1")
    response = requests.delete(f"{BASE_URL}/posts/1")

    assert response.status_code == 200
    assert response.json() == {}
