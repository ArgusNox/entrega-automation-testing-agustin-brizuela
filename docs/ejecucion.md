# Informe de ejecución · 29 de noviembre de 2026

**Resultado de entrega:** 11 aprobadas, 0 fallidas, 0 errores, 0 omitidas, código de salida 0. Duración de la sesión Pytest **60,67 s**. Fueron seis casos de UI con siete ejecuciones por la parametrización del carrito, y cuatro casos de API. La primera prueba comenzó a las 16:26:09, hora de Buenos Aires (UTC−03:00). [HTML de la entrega](../reports/entrega/reporte.html) · [Log con marcas de tiempo](../reports/entrega/execution.log) · [Matriz por caso](trazabilidad.md).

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

La corrida de entrega terminó sin fallos y, por ello, su directorio contiene el HTML y el log. La verificación en un runner de GitHub Actions sigue pendiente de publicación autorizada de la rama.
