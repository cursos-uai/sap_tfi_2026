# D-PAT-SUP-001 — CalculadorEstadoAsistencia

> **CU:** [CU-SUP-001](../03_casos_uso/cu_sup_001_ver_tablero_dia.md)  
> **Diagrama:** [`d_pat_sup_001_strategy_estado.puml`](../../diagrams/plantuml/d_pat_sup_001_strategy_estado.puml)  
> **Estándar:** Cristiá (2015) · [índice patrones](./00_patrones_cristia.md)

---

## Documentación del patrón (formato cátedra)

```
Pattern CalculadorEstadoAsistencia based on Strategy because

Cambios previstos: i) las reglas present / late / early_exit / absent /
scheduled pueden variar según tipo de turno (diurno vs overnight);
ii) pueden aparecer nuevas políticas de evaluación sin rearmar el
tablero; iii) el armado de filas del tablero no debe conocer el detalle
de cada rama.

Funcionalidad: dada una jornada + turno del día, devolver el estado de
asistencia que muestra UI-SUP-TABLERO.

Restricciones de diseño: ConstruirTableroDia pregunta siempre lo mismo
(“¿estado de este empleado?”); la estrategia concreta se elige aparte
(select_estrategia_estado / is_overnight_shift).

where
    Context                 is ConstruirTableroDia
    Context                 is resolve_attendance_status (facade)
    Strategy                is EstrategiaEstado (Protocol)
    Strategy                is método calcular(...)
    ConcreteStrategy        is EstadoVsTurnoEstandar (aplica early_exit)
    ConcreteStrategy        is EstadoTurnoNocturno (no aplica early_exit)
    InterfazAlgoritmo()     is calcular(...)
    Client                  is UI-SUP-TABLERO / GET tablero del día

comments
El Context no bifurca “si nocturno… else…” en cada celda: selecciona
una ConcreteStrategy y delega. InterfazAlgoritmo() es calcular(...) en
todas las estrategias (mismo nombre; no hace falta calificar por
estrategia — Cristiá / Lexi).

ConcreteStrategy se repite una vez por política vigente (estándar /
nocturno). Si mañana aparece otra variante de turno, se agrega otra
cláusula is sin tocar el tablero.

Verificación de completitud (Gamma et al., Strategy): Context,
Strategy, ConcreteStrategy(s), InterfazAlgoritmo() y Client mapeados.
```

---

## Diagrama y código

| | |
|--|--|
| **Diagrama de roles** | [`d_pat_sup_001_strategy_estado.svg`](../../diagrams/plantuml/d_pat_sup_001_strategy_estado.svg) |
| **Secuencia del patrón** | [`d_pseq_sup_001_strategy_estado.svg`](../../diagrams/plantuml/d_pseq_sup_001_strategy_estado.svg) |
| **Código** | `backend/app/services/attendance_status.py` |
| **Tests** | `backend/tests/test_attendance_status.py` (TEST-SUP-001) |

## Secuencia del patrón

![Secuencia del Strategy de estado](../../diagrams/plantuml/d_pseq_sup_001_strategy_estado.svg)

`resolve_attendance_status` elige la estrategia con `select_estrategia_estado` y delega el cálculo en ella.

## Alternativas, beneficios y costos

### Alternativas consideradas

| Alternativa | Por qué no |
|-------------|------------|
| `if es_nocturno … else …` dentro de cada celda del tablero | Duplica la bifurcación y mezcla el armado del tablero con las reglas de estado. |
| Subclases de `Turno` (diurno / nocturno) | Mezcla los datos del turno con la política de estado. |
| Patrón State | El estado se calcula por jornada y no hay transiciones que modelar; solo se necesita calcular un valor. |

### Beneficios

- Un nuevo tipo de turno = una nueva estrategia, sin tocar `ConstruirTableroDia`.
- Las dos políticas se prueban por separado (casos ST-01 a ST-08).
- El tablero solo conoce `calcular(...)`.

### Costos

- Dos estrategias hoy para una diferencia chica (`early_exit` solo aplica al turno estándar).
- Una función de selección más (`select_estrategia_estado`).
- Riesgo de sobre-ingeniería si nunca aparece una tercera variante.
