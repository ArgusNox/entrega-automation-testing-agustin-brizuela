# Informe de ejecución · 29 de noviembre de 2026

El PR #1 se fusionó en `main` el 29/11/2026 con el commit de entrega `65c28e2`. La última corrida de Actions del PR correspondió a `353409c` y aprobó las 11 pruebas en 88,04 s. Al revisar la entrega, GitHub no registraba ninguna corrida en la rama `main` posterior al merge. [PR #1](https://github.com/ArgusNox/proyecto-final-automation-testing-agustin-brizuela/pull/1) · [Commit de entrega](https://github.com/ArgusNox/proyecto-final-automation-testing-agustin-brizuela/commit/65c28e22cb302032aff75450455ed9582142df3f) · [Actions del PR](https://github.com/ArgusNox/proyecto-final-automation-testing-agustin-brizuela/actions/runs/46302997254).

## Historial de GitHub Actions del PR #1

| Commit del PR | Resultado de Pytest | Observación |
|---|---|---|
| [294fdbe](https://github.com/ArgusNox/proyecto-final-automation-testing-agustin-brizuela/actions/runs/46302272312) | 10 aprobadas, 1 error en 67,06 s | UI-04 (Bike Light) agotó la espera del campo de usuario durante la preparación. El artefacto carecía de captura. |
| [e2d331d](https://github.com/ArgusNox/proyecto-final-automation-testing-agustin-brizuela/actions/runs/46302711168) | 9 aprobadas, 2 errores en 64,69 s | UI-04 pasó. Las capturas de UI-03 y UI-06 mostraron Chrome en blanco con URL `data:,`. La causa exacta del error anterior de UI-04 quedó indeterminada. |
| [353409c](https://github.com/ArgusNox/proyecto-final-automation-testing-agustin-brizuela/actions/runs/46302997254) | 11 aprobadas en 88,04 s | Pasaron las siete ejecuciones de UI y las cuatro de API. |

El commit de entrega incluye la captura de fallos durante la preparación en `tests/conftest.py` y un único reintento de navegación en `pages/login_page.py` cuando vence la espera y Chrome permanece en `data:,`.

## Historial de ejecución local

**Corrida local archivada.** 11 aprobadas, 0 fallidas, 0 errores, 0 omitidas, código de salida 0. Duración de la sesión Pytest **60,67 s**. Fueron seis casos de UI con siete ejecuciones por la parametrización del carrito, y cuatro casos de API. La primera prueba comenzó a las 16:26:09, hora de Buenos Aires (UTC−03:00). [HTML de la entrega](../reports/entrega/reporte.html) · [Log con marcas de tiempo](../reports/entrega/execution.log) · [Matriz por caso](trazabilidad.md).

## Entorno

| Componente | Valor observado |
|---|---|
| Sistema | Windows 11, build 26200, PowerShell |
| Runtime | Python 3.12.14 en entorno virtual |
| Dependencias | Pytest 8.3.5, pytest-html 4.1.1, Selenium 4.29.0, Requests 2.32.5 |
| Navegador | Chrome headless 158.0.8127.37, ChromeDriver 158.0.8127.88, ventana solicitada de 1440 × 1000 |
| Servicios | SauceDemo público y JSONPlaceholder por HTTPS |
| Git | Copia del repositorio aprobado, base `7016eab` de `main`, rama local `proyecto-final-integrador` |

## Comandos y resultados

Se inspeccionaron `git status --short --branch`, `git ls-files`, `git log -5 --oneline --decorate`, el README, los módulos, los requisitos, la configuración y los dos archivos de reporte históricos. La copia recién clonada estaba limpia. Se creó la rama con `git switch -c proyecto-final-integrador`.

Se ejecutaron `python -m venv .venv` con el intérprete 3.12.14 disponible en el equipo y `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`. La descarga de dependencias y las pruebas en vivo necesitaron acceso de red. Los siguientes comandos se ejecutaron desde la raíz del proyecto, con el Python del entorno virtual.

| Comando (argumentos después de `python -m`) | Resultado |
|---|---|
| `compileall -q pages tests utils` | En la base, tres errores de sintaxis, salida 1. Tras la corrección, salida 0. [DEF-01](defectos.md). |
| `pytest --collect-only -q` | 11 pruebas recolectadas en 0,16 s. |
| `pytest -v --durations=0` | Primera corrida completa: 10 aprobadas y UI-06 fallida en 84,21 s. [HTML](../reports/primera-corrida/reporte.html) · [log](../reports/primera-corrida/execution.log). |
| `pytest -m checkout --html=../../work/checkout/reporte.html -o log_file=../../work/checkout/execution.log --tb=short` | Antes del ajuste del perfil: 1 fallida, 10 deseleccionadas en 15,54 s. [Copia del reporte](../reports/checkout-aislado/reporte.html). |
| `pytest -m checkout --html=../../work/checkout-perfil/reporte.html -o log_file=../../work/checkout-perfil/execution.log --tb=short` | Con el perfil ajustado: 1 aprobada, 10 deseleccionadas en 5,41 s. |
| `pytest -v --durations=0 --html=reports/entrega/reporte.html -o log_file=reports/entrega/execution.log` | Corrida de entrega: **11 aprobadas en 60,67 s**. |
| `pytest` | Verificación posterior del comando predeterminado del README: **11 aprobadas en 40,68 s**. Generó HTML y log en `reports/ultima/`. |

## Disponibilidad y alcance

JSONPlaceholder respondió durante la corrida de entrega. GET del recurso 1 devolvió 200 en 6,139 s, POST devolvió 201 en 0,230 s, DELETE devolvió 200 en 3,258 s y la consulta del ID inexistente devolvió el 404 esperado en 1,240 s. Son tiempos de respuesta HTTP registrados por Requests. El servicio simula las escrituras. SauceDemo permitió completar la compra y mostró la confirmación prevista. Las verificaciones corresponden al periodo de la corrida. [Log por operación](../reports/entrega/execution.log) · [Guía de JSONPlaceholder](https://jsonplaceholder.typicode.com/guide/).

## Fallos investigados y evidencia

**UI-06, primera corrida.** Selenium lanzó `TimeoutException` esperando el formulario después de pulsar Checkout. La URL y el PNG situaban el navegador en `/cart.html`, con la mochila en el carrito. En el intento aislado se abrió `/checkout-step-one.html`, pero los campos seguían vacíos y la espera del botón Finish agotó sus 10 s. Se conservan ambas capturas. [Carrito](../reports/primera-corrida/evidencias/test_UI_06_confirmar_pedido_20261129_162349_103687.png) · [Formulario](../reports/checkout-aislado/evidencias/test_UI_06_confirmar_pedido_20261129_162433_179923.png).

Se desactivaron el guardado de contraseñas y el aviso de credenciales expuestas en el perfil temporal de WebDriver. Con esa configuración, UI-06 llegó a la confirmación en la verificación aislada y en las dos corridas completas. La interferencia de un diálogo nativo es una explicación probable. La evidencia capturada muestra el contenido de la página y no identifica directamente el diálogo.

**Control del mecanismo de captura.** En un proceso separado se configuró `SAUCEDEMO_USER=qa_user_inexistente` y se ejecutó `pytest tests/test_saucedemo.py::test_UI_01_login_con_usuario_valido_muestra_inventario --html=reports/control-captura/reporte.html -o log_file=reports/control-captura/execution.log --tb=short`. Como UI-01 espera un login válido, falló por `TimeoutException` al esperar el inventario (1 fallida en 13,77 s). El hook produjo PNG, TXT y una imagen embebida en el HTML. Se decodificaron las imágenes embebidas de este control y de la primera corrida y se compararon byte a byte con sus PNG. Este diagnóstico deliberado queda fuera del total de entrega. [Reporte del control](../reports/control-captura/reporte.html) · [PNG](../reports/control-captura/evidencias/test_UI_01_login_con_usuario_valido_muestra_inventario_20261129_162341_341413.png).

La corrida local archivada en `reports/entrega/` terminó sin fallos y su directorio contiene el HTML y el log.
