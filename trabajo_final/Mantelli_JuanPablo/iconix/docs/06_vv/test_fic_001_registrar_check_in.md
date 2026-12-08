# TEST-FIC-001 — Registrar check-in (caja blanca)

| Campo | Valor |
|-------|-------|
| CU | CU-FIC-001 |
| REQ | REQ-FUN-023, 021, 022, 025 |
| ROB controls | CoR check-in (+ Face) · Validar transición · Validar geocerca |
| Código | `punch_validation_chain.py` (par de FIC-002) · `punch_rules` · `geolocation` |
| Criterio | **Cobertura de ramas** |
| Suite | `test_punch_validation_chain.py`, `test_punch_rules.py`, `test_geolocation.py` |

## Grafo (resumen)

```
can_check_in(last)
  ├─ last == "check_in" → False (rechazo doble entrada)
  └─ else → True

validate_location(...)
  distance = haversine(...)
  ├─ distance <= radius → (True, d)
  └─ else → (False, d)
```

<!-- CFG:start -->
## Grafo de flujo de control (criterio: ramas)

Los grafos de las unidades de este CU se generan desde el código (ver [todos los grafos](cfg_grafos_flujo_control.md)). V(G) = decisiones + 1.

| Grafo | Unidad | V(G) | Ramas cubiertas |
|-------|--------|:----:|:---------------:|
| Cadena de validación de check-in | `punch_validation_chain.py` | 8 | 14/14 |

**Cadena de validación de check-in**

![CFG fic001](../../diagrams/cfg/cfg_fic001.svg)

<!-- CFG:end -->

## Casos

| ID | Entrada | Camino | Esperado |
|----|---------|--------|----------|
| CI-01 | last=None | rama allow | can_check_in True |
| CI-02 | last=check_out | rama allow | True |
| CI-03 | last=check_in | rama reject | False + mensaje |
| GPS-01 | mismo punto, r=100 | ≤ | valid |
| GPS-02 | ~50 m, r=100 | ≤ | valid |
| GPS-03 | ~200 m, r=100 | > | invalid |
| GPS-04 | distancia = radio exacto | frontera ≤ | valid; radio-1 → invalid |
| FACE-01 | check-in sin AWS configurado | `VerificarFaceHandler` | abort 503 |
| FACE-02 | check-in con token facial inválido | `VerificarFaceHandler` | abort 400 |
| FACE-03 | check-out (sin facial) | `VerificarFaceHandler` | no aborta |
| FACE-04 | check-in con token facial válido | `VerificarFaceHandler` | no aborta |
| FACE-05 | check-in sin token facial | `VerificarFaceHandler` | abort 400 |
| CI-04 | última = None / check_out (handler) | `ExigirSinEntradaAbiertaHandler` | no aborta |
| ASG-01 | sede inexistente | `ValidarAsignacionHandler` | abort 404 |
| ASG-02 | empleado sin asignación activa en la sede | `ValidarAsignacionHandler` | abort 403 |
| ASG-03 | empleado asignado | `ValidarAsignacionHandler` | carga sede, asignación y última fichada |
| CHN-01 | cadena de check-in completa (cara OK, sin entrada abierta, dentro del radio) | `run_chain` | persiste; orden de handlers |
| CHN-02 | `PersistirPunchHandler` | alta de la fichada | `add` + `commit`; guarda tipo y empleado |
| CHN-03 | cadena sin eslabón que persista | `run_chain` | 500 |
| CHN-04 | cadena sin cara y sin persistir | `build_checkin_chain(...)` | solo Asignación → Entrada abierta → GPS |

> FACE-*, ASG-* y CHN-* se ejecutan en `test_punch_validation_chain.py` (la sesión de base de datos se simula con un doble que responde por modelo; el verificador de token se inyecta). El adapter `face_rekognition` (AWS) no entra en el `--cov` de este TP.

## Evidencia

Ver `evidence/pytest_last_run.txt` y cobertura HTML.
