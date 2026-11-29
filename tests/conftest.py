"""Configuracion y fixtures que usan las pruebas."""

import base64
import logging
import re
from datetime import datetime
from pathlib import Path

import pytest
import pytest_html
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.chrome.options import Options

from utils.helpers import get_env


BASE_URL = get_env("SAUCEDEMO_URL", "https://www.saucedemo.com/")
USERNAME = get_env("SAUCEDEMO_USER", "standard_user")
PASSWORD = get_env("SAUCEDEMO_PASSWORD", "secret_sauce")
logger = logging.getLogger(__name__)
ACTIVE_BROWSER = pytest.StashKey[webdriver.Chrome]()


def _build_driver():
    """Abre Chrome. Por defecto corre sin mostrar la ventana."""
    options = Options()
    # El perfil temporal usa una clave pública de demostración. Evita el diálogo
    # nativo del gestor de claves que puede tomar el foco durante la compra.
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    if get_env("HEADLESS", "true").lower() not in {"0", "false", "no"}:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    return webdriver.Chrome(options=options)


@pytest.fixture
def driver(request):
    browser = _build_driver()
    request.node.stash[ACTIVE_BROWSER] = browser
    request.addfinalizer(browser.quit)
    browser.implicitly_wait(0)
    browser.set_page_load_timeout(30)
    logger.info("Chrome %s | ChromeDriver %s", browser.capabilities["browserVersion"],
                browser.capabilities.get("chrome", {}).get("chromedriverVersion", "").split(" ")[0])
    yield browser
    logger.info("Navegador finalizado")


@pytest.fixture
def logged_driver(driver):
    """Driver que ya entra logueado para probar el inventario."""
    from pages.login_page import LoginPage

    LoginPage(driver).open(BASE_URL).login(USERNAME, PASSWORD)
    return driver


@pytest.fixture(scope="session")
def credentials():
    return {"username": USERNAME, "password": PASSWORD}


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


def pytest_runtest_setup(item):
    logger.info("Inicio %s", item.nodeid)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Guarda una captura y la URL si una prueba falla."""
    outcome = yield
    report = outcome.get_result()
    if report.failed or report.when == "call":
        logger.log(logging.ERROR if report.failed else logging.INFO, "%s | %s | %s | %.3f s",
                   item.nodeid, report.when, report.outcome, report.duration)
    if not report.failed:
        return

    browser = item.stash.get(ACTIVE_BROWSER, None)
    if browser is None:
        return

    html_path = item.config.getoption("htmlpath") or "reports/ultima/reporte.html"
    directory = Path(html_path).resolve().parent / "evidencias"
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    safe_name = re.sub(r"[^\w-]", "_", item.name)[:40]
    screenshot = directory / f"{safe_name}_{timestamp}.png"
    try:
        directory.mkdir(parents=True, exist_ok=True)
        png = browser.get_screenshot_as_png()
        screenshot.write_bytes(png)
        encoded = base64.b64encode(png).decode("ascii")
        report.extras = [*getattr(report, "extras", []), pytest_html.extras.png(encoded, name="Captura UI")]
        screenshot.with_suffix(".txt").write_text(
            f"URL: {browser.current_url}\nTítulo: {browser.title}\n", encoding="utf-8"
        )
        logger.error("Captura de %s en %s", item.nodeid, screenshot)
    except (WebDriverException, OSError):
        logger.exception("Error al recoger evidencia para %s", item.nodeid)
