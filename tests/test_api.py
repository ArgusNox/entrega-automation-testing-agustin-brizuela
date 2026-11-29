"""Pruebas de la API de JSONPlaceholder; POST y DELETE son simulados."""

import logging

import pytest
import requests

pytestmark = pytest.mark.api
BASE_URL = "https://jsonplaceholder.typicode.com"
logger = logging.getLogger(__name__)


def request_json(method, path, expected_status, **kwargs):
    logger.info("%s %s", method, path)
    response = requests.request(method, BASE_URL + path, timeout=(5, 15), **kwargs)
    logger.info("HTTP %s | %.3f s", response.status_code, response.elapsed.total_seconds())
    assert response.status_code == expected_status, response.text[:300]
    assert response.headers.get("Content-Type", "").split(";")[0].strip() == "application/json"
    return response.json()


def test_API_01_leer_publicacion():
    post = request_json("GET", "/posts/1", 200)
    assert isinstance(post, dict)
    assert post["id"] == 1 and post["userId"] == 1
    assert post["title"] == "sunt aut facere repellat provident occaecati excepturi optio reprehenderit"
    assert isinstance(post["body"], str) and post["body"].strip()


def test_API_02_crear_publicacion_simulada():
    payload = {"userId": 1, "title": "Prueba QA", "body": "Alta simulada"}
    post = request_json("POST", "/posts", 201, json=payload)
    assert isinstance(post, dict)
    assert type(post["id"]) is int and post["id"] > 0
    for key, value in payload.items():
        assert post[key] == value


def test_API_03_eliminar_publicacion_simulada():
    assert request_json("DELETE", "/posts/1", 200) == {}


def test_API_04_publicacion_inexistente():
    assert request_json("GET", "/posts/999999", 404) == {}
