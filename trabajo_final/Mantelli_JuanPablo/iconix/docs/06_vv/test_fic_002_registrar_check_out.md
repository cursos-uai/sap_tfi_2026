# TEST-FIC-002 — Registrar check-out (caja blanca)

| Campo | Valor |
|-------|-------|
| CU | CU-FIC-002 |
| REQ | REQ-FUN-024, 021, 022, 026 |
| ROB / PAT | CadenaValidacionCheckOut (Chain of Responsibility) |
| Código | `punch_validation_chain.py` · `punch_rules` · `geolocation` |
| Criterio | **Cobertura de ramas** + orden/abort de cadena |
| Suite | `test_punch_validation_chain.py`, `test_punch_rules.py`, `test_geolocation.py` |

## Grafo (resumen)

```
build_checkout_chain
  ValidarAsignacionHandler
    → ExigirCheckInAbiertoHandler  (abort 400 si no abierta)
    → ValidarGPSHandler            (abort 400 si fuera radio)
    → PersistirPunchHandler

can_check_out(last)  (regla del eslabón abierto)
  ├─ last == "check_in" → True
  └─ else → False
```

<!-- CFG:start -->
## Grafo de flujo de control (criterio: ramas)

Los grafos de las unidades de este CU se generan desde el código (ver [todos los grafos](cfg_grafos_flujo_control.md)). V(G) = decisiones + 1.

| Grafo | Unidad | V(G) | Ramas cubiertas |
|-------|--------|:----:|:---------------:|
| Cadena de validación de check-out | `punch_validation_chain.py` | 5 | 8/8 |

**Cadena de validación de check-out**

![CFG fic002](../../diagrams/cfg/cfg_fic002.svg)

<!-- CFG:end -->

## Casos

| ID | Escenario | Esperado |
|----|-----------|----------|
| CO-01 | last=check_in | allow |
| CO-02 | last=None | reject |
| CO-03 | last=check_out | reject |
| CO-04 | orden handlers checkout | Asig→Abierta→GPS→Persist |
| CO-05 | abort GPS | no llama Persist |
| CO-06 | GPS dentro/fuera | ok / PunchChainAbort |
| GPS-* | geocerca compartida FIC-001 | ≤ / > |
| ASG-* | asignación (sede inexistente 404 / sin asignación 403 / ok): compartida con FIC-001 | ver [TEST-FIC-001](./test_fic_001_registrar_check_in.md) |
| CO-07 | cadena de check-out completa (entrada abierta, dentro del radio) | persiste; Persist es el último eslabón |

## Evidencia

`evidence/pytest_last_run.txt`
