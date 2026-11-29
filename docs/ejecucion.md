# Informe de ejecución · 29 de noviembre de 2026

Este informe guarda los resultados de la corrida local y de las pruebas de GitHub Actions del PR #1. Cada resultado corresponde al commit y al momento indicados. Para ver ejecuciones posteriores, consultá la pestaña [Actions](https://github.com/ArgusNox/proyecto-final-automation-testing-agustin-brizuela/actions).

El PR #1 se fusionó en `main` con el commit `65c28e2`. La última corrida de Actions de ese PR fue sobre `353409c`: aprobó las 11 pruebas en 88,04 s. En ese momento, GitHub todavía no mostraba ejecuciones posteriores en `main`. [PR #1](https://github.com/ArgusNox/proyecto-final-automation-testing-agustin-brizuela/pull/1) · [Commit](https://github.com/ArgusNox/proyecto-final-automation-testing-agustin-brizuela/commit/65c28e22cb302032aff75450455ed9582142df3f) · [Actions del PR](https://github.com/ArgusNox/proyecto-final-automation-testing-agustin-brizuela/actions/runs/46302997254).

## Historial de GitHub Actions del PR #1

| Commit del PR | Resultado de Pytest | Observación |
|---|---|---|
| [294fdbe](https://github.com/ArgusNox/proyecto-final-automation-testing-agustin-brizuela/actions/runs/46302272312) | 10 aprobadas, 1 error en 67,06 s | UI-04 (Bike Light) agotó la espera del campo de usuario durante la preparación. El artefacto carecía de captura. |
| [e2d331d](https://github.com/ArgusNox/proyecto-final-automation-testing-agustin-brizuela/actions/runs/46302711168) | 9 aprobadas, 2 errores en 64,69 s | UI-04 pasó. Las capturas de UI-03 y UI-06 mostraron Chrome en blanco con URL `data:,`. La causa exacta del error anterior de UI-04 quedó indeterminada. |
| [353409c](https://github.com/ArgusNox/proyecto-final-automation-testing-agustin-brizuela/actions/runs/46302997254) | 11 aprobadas en 88,04 s | Pasaron las siete ejecuciones de UI y las cuatro de API. |

El commit de entrega incluye la captura de fallos durante la preparación en `tests/conftest.py` y un único reintento de navegación en `pages/login_page.py` cuando vence la espera y Chrome permanece en `data:,`.

## Corrida local de entrega

En esta corrida pasaron las 11 pruebas: seis casos de UI (siete ejecuciones por las dos variantes del carrito) y cuatro de API. No hubo fallos ni pruebas omitidas. Pytest tardó **60,67 s**. La corrida empezó a las 16:26:09, hora de Buenos Aires (UTC−03:00). [Reporte HTML](../reports/entrega/reporte.html) · [Log](../reports/entrega/execution.log) · [Matriz de trazabilidad](trazabilidad.md).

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

La revisión inicial incluyó el estado de Git, los archivos del proyecto, el README, las dependencias, la configuración y los reportes de la preentrega. La copia recién clonada estaba limpia. El trabajo se hizo en la rama `proyecto-final-integrador`.

Se creó el entorno con Python 3.12.14 y se instalaron las dependencias desde `requirements.txt`. Tanto la instalación como las pruebas en vivo necesitaron conexión a Internet. Los comandos de la tabla se ejecutaron desde la carpeta raíz, usando Python del entorno virtual.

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

Durante la corrida, JSONPlaceholder respondió a las cuatro pruebas: GET devolvió 200, POST 201, DELETE 200 y el ID inexistente 404. Requests registró los tiempos que aparecen en el log. JSONPlaceholder simula las escrituras. En SauceDemo se completó la compra y apareció el mensaje de confirmación. Estos resultados corresponden a esa corrida. [Log por operación](../reports/entrega/execution.log) · [Guía de JSONPlaceholder](https://jsonplaceholder.typicode.com/guide/).

## Fallos investigados y evidencia

**UI-06, primera corrida.** Selenium agotó el tiempo de espera del formulario después de pulsar Checkout. La captura y la URL mostraban `/cart.html` con la mochila en el carrito. En la prueba aislada se abrió `/checkout-step-one.html`, pero los campos quedaron vacíos y la espera del botón Finish llegó a 10 s. Se guardaron las dos capturas. [Carrito](../reports/primera-corrida/evidencias/test_UI_06_confirmar_pedido_20261129_162349_103687.png) · [Formulario](../reports/checkout-aislado/evidencias/test_UI_06_confirmar_pedido_20261129_162433_179923.png).

En el perfil temporal de WebDriver se desactivaron el guardado de contraseñas y el aviso de credenciales expuestas. Después de ese cambio, UI-06 llegó a la confirmación en la prueba aislada y en las dos corridas completas. Es posible que un aviso del gestor de contraseñas hubiera interferido, pero las capturas no muestran ese diálogo y no permiten confirmarlo.

**Prueba de las capturas.** Para comprobar el mecanismo, se ejecutó UI-01 con el usuario inválido `qa_user_inexistente`. La prueba falló al esperar el inventario, como era de esperarse: el caso requiere un login válido. El hook guardó un PNG y un TXT con la URL y el título, y añadió la imagen al HTML. Las imágenes del control y de la primera corrida se compararon byte por byte con sus PNG. Esta prueba intencional no forma parte de las once ejecuciones de entrega. [Reporte del control](../reports/control-captura/reporte.html) · [PNG](../reports/control-captura/evidencias/test_UI_01_login_con_usuario_valido_muestra_inventario_20261129_162341_341413.png).

