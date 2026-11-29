# Proyecto Final Integrador de Automatización QA

Este proyecto amplía la preentrega de Agustín Brizuela. Automatiza el recorrido de compra en SauceDemo, desde el login hasta la confirmación, y verifica el contrato HTTP de JSONPlaceholder. La suite contiene seis casos de UI y cuatro de API. El carrito se ejecuta con dos productos, para un total de once ejecuciones.

## Instalación

Se necesitan Python 3.10 o superior, Git, acceso a Internet y Google Chrome para las pruebas de UI. Selenium Manager resuelve el controlador compatible y puede descargarlo en el primer uso. Basta con Python y las dependencias del proyecto para correr el grupo de API.

Desde la raíz del repositorio, en PowerShell:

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

Los ejemplos siguientes usan PowerShell. En Linux o macOS se sustituye el ejecutable por `.venv/bin/python`.

```powershell
.\.venv\Scripts\python.exe -m pytest -m ui
.\.venv\Scripts\python.exe -m pytest -m api
.\.venv\Scripts\python.exe -m pytest tests/test_saucedemo.py::test_UI_06_confirmar_pedido
```

Chrome se inicia en modo headless, con un perfil temporal por prueba. Para ver la ventana, configurar `$env:HEADLESS = "false"` antes de ejecutar. Las variables opcionales `SAUCEDEMO_URL`, `SAUCEDEMO_USER` y `SAUCEDEMO_PASSWORD` permiten cambiar el sitio o la cuenta de demostración. El valor predeterminado apunta al sitio público con su usuario estándar. Las credenciales de prueba inválidas y los datos de envío son ficticios.

## Cómo leer los resultados

Pytest genera un HTML autocontenido en `reports/ultima/reporte.html` y registra la actividad en `reports/ultima/execution.log`. Abrir el HTML en un navegador y expandir la fila de interés para ver el resultado, la duración y, ante un fallo, la traza. Filtrar el log por el identificador del caso para revisar la fase, el estado HTTP o la versión del navegador.

Ante una falla de UI con navegador disponible, el proyecto guarda el PNG y un TXT con URL y título en `evidencias/`, junto al HTML, e incorpora la imagen al reporte. El nombre contiene el test y la fecha/hora. El HTML y el log de trabajo se reemplazan en cada corrida. Para archivar otra ejecución, usar una carpeta nueva en ambas opciones:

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
| `reports/reporte.html`, `reports/execution.log` | Evidencias históricas de la preentrega. |

## Alcance de la integración

JSONPlaceholder expone datos públicos de muestra y simula POST y DELETE. Se comprueban los códigos HTTP y el JSON de respuesta de cada operación. Las pruebas son independientes del orden y de las escrituras anteriores. [Guía del servicio](https://jsonplaceholder.typicode.com/guide/).

El [flujo de GitHub Actions](.github/workflows/qa.yml) está preparado para pull requests a `main` y ejecución manual. Usa Python 3.12 en Windows, instala las dependencias y conserva `reports/ultima/` durante 14 días como artefacto `resultados-pytest`. Solo requiere los permisos de lectura del repositorio y acceso a los dos servicios públicos. La imagen del runner incluye Chrome y ChromeDriver. [Inventario oficial del runner](https://github.com/actions/runner-images/blob/main/images/windows/Windows2025-Readme.md).

El repositorio de entrega es [ArgusNox/proyecto-final-automation-testing-agustin-brizuela](https://github.com/ArgusNox/proyecto-final-automation-testing-agustin-brizuela).

El PR #1 se fusionó en `main` el 29/11/2026 con el commit de entrega `65c28e2`. La última corrida de Actions del PR correspondió a `353409c` y aprobó las 11 pruebas en 88,04 s. Al revisar la entrega, GitHub no registraba ninguna corrida en la rama `main` posterior al merge. [PR #1](https://github.com/ArgusNox/proyecto-final-automation-testing-agustin-brizuela/pull/1) · [Commit de entrega](https://github.com/ArgusNox/proyecto-final-automation-testing-agustin-brizuela/commit/65c28e22cb302032aff75450455ed9582142df3f) · [Actions del PR](https://github.com/ArgusNox/proyecto-final-automation-testing-agustin-brizuela/actions/runs/46302997254).
