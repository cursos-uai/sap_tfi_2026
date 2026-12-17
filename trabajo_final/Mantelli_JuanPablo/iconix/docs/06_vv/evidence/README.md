# Evidencia V&V

- [`pytest_last_run.txt`](./pytest_last_run.txt) — última corrida: resultado de pytest, cobertura por módulo, resumen **líneas / ramas**, justificación de cada rama sin cubrir y sección informativa del router `pre_liquidations`.
- [`run_evidence.py`](./run_evidence.py) — regenera el archivo anterior (corre pytest con `pytest-cov`, calcula el resumen desde el JSON de cobertura y lista las ramas sin cubrir con su justificación).
**Un solo número de cobertura de ramas:** el del resumen de `pytest_last_run.txt` (coverage.py, 7 módulos de control). Los grafos de flujo de control tienen su propio recuento por decisión modelada; es otra medición y no se usa como control cruzado.
