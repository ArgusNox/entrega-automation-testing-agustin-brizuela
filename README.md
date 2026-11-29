# Proyecto Final Integrador de Automatización QA

En esta versión amplié el trabajo que empecé en la preentrega. Las pruebas recorren SauceDemo desde el inicio de sesión hasta la confirmación de una compra. También comprueban respuestas de JSONPlaceholder. Hay seis casos de UI y cuatro de API; como el carrito se prueba con dos productos, Pytest ejecuta once pruebas en total.

## Instalación

Para correr las pruebas de UI necesitás Python 3.10 o superior, Git, conexión a Internet y Google Chrome. La primera vez, Selenium Manager descarga el controlador compatible con tu versión de Chrome. Para las pruebas de API alcanza con Python, las dependencias e Internet.

En PowerShell, abrí la carpeta del proyecto y ejecutá:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest
```

En Linux o macOS:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pytest
```

## Ejecución

Estos comandos son para PowerShell. Si usás Linux o macOS, reemplazá el ejecutable de Windows por `.venv/bin/python`.

```powershell
.\.venv\Scripts\python.exe -m pytest -m ui
.\.venv\Scripts\python.exe -m pytest -m api
.\.venv\Scripts\python.exe -m pytest tests/test_saucedemo.py::test_UI_06_confirmar_pedido
```

Por defecto, Chrome corre en segundo plano. Cada prueba de UI abre una sesión nueva. Si querés ver la ventana, antes de correr Pytest configurá `$env:HEADLESS = "false"`. También podés cambiar el sitio o la cuenta con `SAUCEDEMO_URL`, `SAUCEDEMO_USER` y `SAUCEDEMO_PASSWORD`. En `data/saucedemo.json` están las credenciales de prueba y los datos de envío de ejemplo.

## Cómo leer los resultados

Pytest guarda el reporte HTML en `reports/ultima/reporte.html` y el log en `reports/ultima/execution.log`. Abrí el HTML en un navegador y desplegá el caso que quieras revisar. Ahí vas a ver el resultado, la duración y el detalle de cualquier fallo. En el log, buscá el identificador del test para encontrar los pasos registrados, la respuesta HTTP o la versión de Chrome.

Si falla una prueba de UI y Chrome sigue abierto, Pytest guarda una captura PNG y un archivo TXT con la URL y el título de la página. Ambos quedan en `evidencias/`, junto al reporte, y la captura también aparece dentro del HTML. El nombre incluye el test y la fecha. Cada corrida reemplaza el reporte y el log. Si querés conservarlos, guardalos en una carpeta nueva:

```powershell
.\.venv\Scripts\python.exe -m pytest -v --durations=0 --html=reports/mi-corrida/reporte.html -o log_file=reports/mi-corrida/execution.log
```

## Estructura y evidencias

| Ubicación | Contenido |
|---|---|
| `pages/` | Page Objects de login, inventario, carrito y checkout. Contienen selectores, acciones y esperas explícitas. |
| `tests/` | Casos de UI con Selenium, API con Requests y fixtures de Pytest para sesiones, logging y capturas. |
| `data/saucedemo.json`, `utils/helpers.py` | Datos de escenarios y lectura de configuración por entorno. |
| [Diseño y casos](docs/diseno.md) | Épicas, features, historias, criterios, precondiciones, pasos y resultados esperados. |
| [Matriz de trazabilidad](docs/trazabilidad.md) | Relación de historias con casos y resultados por variante. |
| [Informe de ejecución](docs/ejecucion.md) | Entorno, comandos, tiempos, incidencias y verificación posterior. |
| [Registro de defectos](docs/defectos.md) | Defectos reproducidos, severidad, prioridad, estado y evidencia. |
| [HTML local de entrega](reports/entrega/reporte.html) · [log](reports/entrega/execution.log) | Evidencia de la corrida local de 60,67 s, anterior a las verificaciones del PR. |
| [Primera corrida](reports/primera-corrida/reporte.html) · [control de captura](reports/control-captura/reporte.html) | Diagnóstico del checkout y comprobación intencional del mecanismo de evidencia. |
| `reports/reporte.html`, `reports/execution.log` | Reportes y logs de la entrega anterior, conservados como referencia. |

## Alcance de la integración

JSONPlaceholder ofrece datos de ejemplo y simula las operaciones POST y DELETE. Las pruebas revisan el código HTTP y el JSON que devuelve cada petición; no esperan que los cambios queden guardados. [Guía del servicio](https://jsonplaceholder.typicode.com/guide/).

El [workflow de GitHub Actions](.github/workflows/qa.yml) corre cuando se abre un pull request a `main` y también se puede iniciar a mano. Usa Windows con Python 3.12, instala las dependencias y guarda `reports/ultima/` como artefacto durante 14 días. Necesita conexión a Internet para instalar los paquetes y acceder a SauceDemo y JSONPlaceholder. El runner ya incluye Chrome y ChromeDriver. [Detalles del runner](https://github.com/actions/runner-images/blob/main/images/windows/Windows2025-Readme.md).

El código está publicado en mi [repositorio de GitHub](https://github.com/ArgusNox/proyecto-final-automation-testing-agustin-brizuela).

Las ejecuciones más recientes están en la pestaña [GitHub Actions](https://github.com/ArgusNox/proyecto-final-automation-testing-agustin-brizuela/actions). En `docs/ejecucion.md` dejé el detalle de las corridas y de los fallos que se investigaron.
