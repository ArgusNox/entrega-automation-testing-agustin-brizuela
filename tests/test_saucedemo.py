"""Pruebas principales de SauceDemo.

Cada prueba abre su propio navegador y no usa el estado de otra.
"""

import json
import re
from pathlib import Path
from urllib.parse import urlsplit

import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

pytestmark = pytest.mark.ui
DATA = json.loads((Path(__file__).resolve().parents[1] / "data/saucedemo.json").read_text(encoding="utf-8"))


@pytest.mark.login
def test_UI_01_login_con_usuario_valido_muestra_inventario(driver, base_url, credentials):
    """Con los datos correctos se entra al inventario."""
    LoginPage(driver).open(base_url).login(credentials["username"], credentials["password"])

    inventory = InventoryPage(driver).wait_until_loaded()
    assert "/inventory.html" in driver.current_url
    assert inventory.product_names()


@pytest.mark.catalog
def test_UI_02_catalogo_muestra_lista_nombre_y_precio(logged_driver):
    """Cada producto tiene nombre y precio."""
    inventory = InventoryPage(logged_driver).wait_until_loaded()
    names = inventory.product_names()
    prices = inventory.product_prices()

    assert len(names) >= 1
    assert len(names) == len(prices)
    assert all(name.strip() for name in names)
    assert all(re.fullmatch(r"\$\d+\.\d{2}", price) for price in prices)


@pytest.mark.catalog
def test_UI_03_catalogo_contiene_productos_esperados(logged_driver):
    """Se revisan dos productos que tienen que estar en la lista."""
    inventory = InventoryPage(logged_driver).wait_until_loaded()
    names = inventory.product_names()

    for product in DATA["products"]:
        assert product in names


@pytest.mark.cart
@pytest.mark.parametrize("product", DATA["products"])
def test_UI_04_agregar_producto_muestra_el_item_correcto_en_carrito(logged_driver, product):
    """El producto agregado aparece en el carrito."""
    InventoryPage(logged_driver).wait_until_loaded().add_product(product).cart()

    cart = CartPage(logged_driver).wait_until_loaded()
    assert cart.product_names() == [product]
    assert len(cart.product_prices()) == 1
    assert re.fullmatch(r"\$\d+\.\d{2}", cart.product_prices()[0])


@pytest.mark.login
def test_UI_05_login_invalido_permanece_en_acceso(driver, base_url):
    data = DATA["invalid_login"]
    page = LoginPage(driver).open(base_url).submit(data["username"], data["password"])
    assert data["error"] in page.error_message()
    assert urlsplit(driver.current_url).path.rstrip("/") == urlsplit(base_url).path.rstrip("/")


@pytest.mark.checkout
def test_UI_06_confirmar_pedido(logged_driver):
    product = DATA["products"][0]
    InventoryPage(logged_driver).wait_until_loaded().add_product(product).cart()
    cart = CartPage(logged_driver).wait_until_loaded()
    assert cart.product_names() == [product]
    cart.checkout()
    checkout = CheckoutPage(logged_driver)
    checkout.enter_customer(**DATA["customer"])
    assert checkout.summary_products() == [product]
    assert checkout.finish() == "Thank you for your order!"
    assert urlsplit(logged_driver.current_url).path == "/checkout-complete.html"
