# V&V — Testing y evidencias (CORE)

> Hito 4 del checklist SAP-TFI-2026. Fuentes del curso: *Testing*, *Testing estructural*, *Práctica* (FCEIA) + DDT del apunte ICONIX §12.

## Qué pide el trabajo

En la checklist interactiva, la sección **Testing estructural** exige, para el alcance CORE:

| Criterio | Qué entregar |
|----------|----------------|
| Unidad + dominio de entrada | Función/control bajo prueba, entradas concretas, salida esperada |
| Grafo de flujo de control | Nodos/decisiones alineados al código → [grafos CFG](cfg_grafos_flujo_control.md) (9 grafos, V(G), caminos base y ramas por decisión) |
| Criterio de cobertura declarado | sentencias / **ramas** / condiciones / caminos |
| Conjunto que satisface el criterio | tabla entrada → camino → esperado → obtenido |
| Cobertura medida | reporte verificable (`pytest-cov`) |
| Normales, límites y fallas | casos que buscan defectos |
| Re-ejecutables + registro | ambiente, versión, fecha, estado |
| Trazabilidad hasta TEST | cada REQ CORE tiene al menos una prueba |

ICONIX (DDT): ≥1 prueba de unidad por **control** del diagrama de robustez; caminos básicos **y** alternativos.

## Alcance CORE de este TP

| TEST | CU | Unidad de código (control) | Criterio |
|------|-----|----------------------------|----------|
| [TEST-FIC-001](./test_fic_001_registrar_check_in.md) | CU-FIC-001 | `punch_validation_chain` (CoR + Face) + `punch_rules` + `geolocation` | ramas |
| [TEST-FIC-002](./test_fic_002_registrar_check_out.md) | CU-FIC-002 | `punch_validation_chain` (CoR) + `punch_rules` + `geolocation` | ramas |
| [TEST-SUP-001](./test_sup_001_ver_tablero_dia.md) | CU-SUP-001 | `attendance_status` | ramas |
| [TEST-SUP-005](./test_sup_005_consultar_horas_equipo.md) | CU-SUP-005 | `overtime_rules` + `payroll_export` (Adapter); controles `review` / `export` del router `pre_liquidations` | ramas |
| [TEST-SUP-006](./test_sup_006_revisar_inconsistencias.md) | CU-SUP-006 | `punch_inconsistencies` / Command / historial / IA | ramas |

Código: `backend/tests/`. Evidencia de corrida: [`pytest_last_run.txt`](./evidence/pytest_last_run.txt) · [README de evidencias](./evidence/README.md).

## Resultado de la última corrida

Fuente: [`evidence/pytest_last_run.txt`](./evidence/pytest_last_run.txt) (corrida real del 2026-11-28 UTC, Python 3.9.6). **Criterio declarado: ramas.** Este es el **único número de cobertura de ramas** del TP: lo mide `coverage.py` (`--cov-branch`) sobre los 7 módulos de control completos.

| Concepto | Resultado |
|----------|-----------|
| Pruebas pytest (todo `backend/tests/`) | **165 passed** |
| Cobertura de los 7 módulos de control · líneas | **99%** (541 / 546 sentencias) |
| Cobertura de los 7 módulos de control · **ramas** | **96%** (158 / 164 ramas) |

Módulos del total: `punch_rules`, `geolocation`, `attendance_status`, `overtime_rules`, `punch_validation_chain`, `punch_inconsistencies`, `payroll_export`.

**Fuera del total (informativo):** `routers/pre_liquidations.py` — se prueban `review` y `export` (CU-SUP-005); el archivo completo está al **52% en líneas y 32% en ramas** porque crear, listar, refrescar y anular quedan fuera del alcance CORE. Comando: `pytest tests/ --cov=app.routers.pre_liquidations --cov-branch`.

**Las 6 ramas sin cubrir** (de 164) están justificadas una por una al final de `pytest_last_run.txt`: 4 son código defensivo no alcanzable y 2 son sentencias `continue` que sí ejecutan los tests pero que `coverage.py` no registra en Python 3.9.

> Los [grafos de flujo de control](cfg_grafos_flujo_control.md) cuentan otra cosa: las ramas de las decisiones modeladas en 9 unidades, con el test que recorre cada una. Es una medición distinta (otro universo y otro método de conteo), por lo que sus números no se comparan con el de arriba.

> La columna *Cover* de `pytest-cov` con `--cov-branch` mezcla líneas y ramas (98% en esta corrida); por eso el resumen separado figura al final de `pytest_last_run.txt`.

## Cómo re-ejecutar

> **Nota:** estos comandos se ejecutan desde el repositorio de la aplicación (raíz del monorepo con `backend/` y `deploy/iconix/`), no desde el paquete de entrega académica.

Todo junto (pytest + resumen + justificación de ramas sin cubrir → `pytest_last_run.txt`):

```bash
python3 deploy/iconix/docs/06_vv/evidence/run_evidence.py
python3 deploy/iconix/diagrams/cfg/gen_cfg.py   # después: verifica que cada test citado figure PASSED
```

Equivalente manual (solo la corrida):

```bash
cd backend
pip install pytest pytest-cov
python -m pytest tests/ -v \
  --cov=app.services.punch_rules --cov=app.services.geolocation \
  --cov=app.services.attendance_status --cov=app.services.overtime_rules \
  --cov=app.services.punch_validation_chain --cov=app.services.punch_inconsistencies \
  --cov=app.services.payroll_export --cov-branch \
  --cov-report=term-missing --cov-report=html:../deploy/iconix/docs/06_vv/evidence/htmlcov
```

> **Nota:** se mide la **cadena** (CoR check-in/out, incl. `VerificarFaceHandler` con mocks) y **inconsistencias**.  
> No se incluye `face_rekognition` (adapter AWS) en el `--cov`: el facial de dominio se cubre en la cadena; el cliente AWS queda fuera de la cov de controles de este TP.
