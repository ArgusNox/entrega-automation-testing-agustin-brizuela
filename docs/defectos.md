# Defectos encontrados

| ID | Componente | Severidad | Prioridad | Estado | Impacto |
|---|---|---|---|---|---|
| DEF-01 | Paquetes de Python | Bloqueante | Alta | Corregido y verificado | Un error de sintaxis impedía que Pytest cargara las pruebas. |

### DEF-01 · Un error de sintaxis impedía cargar las pruebas

Para reproducirlo, usá Python 3.12.14 y los archivos del commit `7016eab`. Ejecutá `python -m compileall -q pages tests utils`. El comando debería terminar con código 0, pero devolvía 1 y mostraba `SyntaxError: unexpected character after line continuation character` en `pages/__init__.py`, `tests/__init__.py` y `utils/__init__.py`. Los tres archivos empezaban con los bytes `5c 6e`.

El mismo error apareció al compilar dos veces los archivos del commit original. En la rama final se reemplazó el texto inválido por docstrings. Después, la compilación terminó con código 0 y Pytest encontró las once pruebas. [Evidencia por archivo](../reports/compilacion-base.txt) · [Corrida local](../reports/entrega/reporte.html).

También se registraron el timeout inicial del checkout y un fallo provocado para probar las capturas. La evidencia no alcanza para atribuir esos dos casos a un defecto de SauceDemo. [Detalle y capturas](ejecucion.md).
