# Matriz de trazabilidad

Corrida de entrega del 29/11/2026. Los identificadores de los nodos Pytest usan guion bajo, por ejemplo `test_UI_06_confirmar_pedido`. Cada fila corresponde a una ejecución del [reporte HTML](../reports/entrega/reporte.html). La duración es la que presenta pytest-html, incluida la preparación y el cierre. [Criterios y pasos de los casos](diseno.md).

| Historia | Caso | Escenario o variante | Resultado | Duración HTML |
|---|---|---|---|---:|
| HU-01 | UI-01 | Login válido e inventario visible | Aprobado | 4 s |
| HU-03 | UI-02 | Nombres y precios del catálogo | Aprobado | 4 s |
| HU-03 | UI-03 | Productos esperados | Aprobado | 4 s |
| HU-04 | UI-04 | Carrito · Sauce Labs Backpack | Aprobado | 4 s |
| HU-04 | UI-04 | Carrito · Sauce Labs Bike Light | Aprobado | 4 s |
| HU-02 | UI-05 | Rechazo de credenciales inválidas | Aprobado | 4 s |
| HU-05 | UI-06 | Compra hasta confirmación | Aprobado | 26 s |
| HU-06 | API-01 | GET de publicación 1 | Aprobado · 200 | 6 s |
| HU-07 | API-02 | POST de publicación | Aprobado · 201 | 233 ms |
| HU-08 | API-03 | DELETE de publicación 1 | Aprobado · 200 | 3 s |
| HU-06 | API-04 | GET de publicación inexistente | Aprobado · 404 | 1 s |

## Requisitos del framework

| ID | Requisito verificable | Evidencia |
|---|---|---|
| QA-01 | Cada caso de UI crea su propio perfil y sesión. Los de API usan datos independientes. | [Fixtures](../tests/conftest.py), [log por caso](../reports/entrega/execution.log) y [ejecución aislada de UI-06](ejecucion.md). |
| QA-02 | Las páginas encapsulan interacción y esperas. UI-04 toma sus dos productos del JSON. | [Páginas](../pages), [datos](../data/saucedemo.json) y dos filas UI-04 en la matriz. |
| QA-03 | Los cuatro casos HTTP validan estado, tipo de contenido y cuerpo con timeouts. | [Pruebas API](../tests/test_api.py) y estados HTTP en el log. |
| QA-04 | Un fallo de UI con navegador activo genera evidencia local e imagen embebida. | [Control de captura](../reports/control-captura/reporte.html) y [fallo observado en UI-06](../reports/primera-corrida/reporte.html). |
| QA-05 | Se conservan entorno, duración, fallos y defectos reproducidos. | [Informe](ejecucion.md) y [registro de defectos](defectos.md). |
