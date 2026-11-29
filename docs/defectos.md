# Registro de defectos

| ID | Componente | Severidad | Prioridad | Estado | Impacto |
|---|---|---|---|---|---|
| DEF-01 | Framework de la preentrega | Bloqueante | Alta | Corregido y verificado | Python rechazaba los inicializadores de los tres paquetes e impedía cargar la suite. |

### DEF-01 · Error de sintaxis al cargar los paquetes

**Entorno y reproducción.** Con Python 3.12.14 y los archivos del commit `7016eab`, ejecutar `python -m compileall -q pages tests utils`. Se esperaba código de salida 0. La ejecución devolvió 1 con `SyntaxError: unexpected character after line continuation character` en la línea 1 de `pages/__init__.py`, `tests/__init__.py` y `utils/__init__.py`. Cada archivo contenía los bytes hexadecimales `5c 6e`.

**Evidencia y verificación.** Se volvió a compilar dos veces el contenido de cada archivo leído desde el commit original y se reprodujo el mismo error. En la rama final se sustituyó el texto inválido por docstrings. La compilación terminó con código 0 y Pytest recolectó las once variantes. [Evidencia por archivo](../reports/compilacion-base.txt) · [Ejecución de la suite reparada](../reports/entrega/reporte.html).

El timeout de checkout quedó documentado como incidencia de ejecución. El fallo provocado para verificar las capturas también tiene reporte propio. La evidencia de esta entrega no permite atribuir ninguno de los dos a un defecto de SauceDemo. [Detalle y capturas](ejecucion.md).
