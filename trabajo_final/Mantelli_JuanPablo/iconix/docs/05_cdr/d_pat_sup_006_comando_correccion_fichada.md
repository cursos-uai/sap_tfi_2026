# D-PAT-SUP-006 — ComandoCorreccionFichada

> **CU:** [CU-SUP-006](../03_casos_uso/cu_sup_006_revisar_inconsistencias_corregir_fichadas.md)  
> **Diagrama:** [`d_pat_sup_006_comando_correccion_fichada.puml`](../../diagrams/plantuml/d_pat_sup_006_comando_correccion_fichada.puml)  
> **Estándar:** Cristiá (2015) · [índice patrones](./00_patrones_cristia.md)

---

## Documentación del patrón (formato cátedra)

```
Pattern ComandoCorreccionFichada based on Command because

Cambios previstos: i) pueden aparecer nuevos tipos de corrección
(set_checkout, adjust_punch, futuros) sin mezclar validación + mutación
+ auditoría en el router; ii) cada pedido debe quedar encapsulado para
reutilizarlo desde Anomalías o desde Editar en Horas; iii) la auditoría
(CorreccionFichada / anomaly_kind) acompaña siempre a la mutación.

Funcionalidad: el Supervisor/Dueño corrige una jornada (cargar salida
administrativa o ajustar horario) con motivo auditado.

Restricciones de diseño: el Invoker solo llama execute(); no conoce el
detalle de cada ConcreteCommand; la detección de anomalías y la IA no
son el patrón (capas satélite).

where
    Command                 is PunchCorrectionCommand (ABC)
    ConcreteCommand         is SetCheckoutCommand
    ConcreteCommand         is AdjustPunchCommand
    Invoker                 is AplicarCorreccionFichada (routers/punch_corrections.py: correct_punch)
    Receiver                is Fichada (TimePunch)
    Receiver                is CorreccionFichada (auditoría de corrección)
    Client                  is AplicarCorreccionFichada (correct_punch: arma el comando según el body del pedido)
    Execute()               is PunchCorrectionCommand.execute(db)

comments
Command encapsula “validar + mutar + auditar” como una unidad. En el
código, correct_punch hace de Client (instancia SetCheckoutCommand o
AdjustPunchCommand con los datos del pedido) y de Invoker (llama a
execute(db)) a la vez; el Supervisor/Dueño y las pantallas (Anomalías,
Editar en Horas) solo envían el pedido HTTP, no son roles GoF.

ConcreteCommand se repite por cada acción vigente. Receiver aparece
dos veces (fichada mutada + registro de auditoría). Las capas
satélite (detector punch_inconsistencies, historial, anomaly_ai) no
son participantes GoF del Command: sugieren o priorizan; no ejecutan
la corrección.

Verificación de completitud (Gamma et al., Command): Command,
ConcreteCommand(s), Invoker, Receiver, Client y Execute() mapeados.
```

---

## Capas satélite (no son el Command)

| Capa | Rol |
|------|-----|
| Detector de reglas | `punch_inconsistencies.py` |
| Historial / semáforo | `employee_anomaly_history.py` |
| IA (opcional) | `anomaly_ai.py` — sugiere; **no** corrige |

## Diagrama y código

| | |
|--|--|
| **Diagrama de roles** | [`d_pat_sup_006_comando_correccion_fichada.svg`](../../diagrams/plantuml/d_pat_sup_006_comando_correccion_fichada.svg) |
| **Secuencia del patrón** | [`d_pseq_sup_006_command_correccion.svg`](../../diagrams/plantuml/d_pseq_sup_006_command_correccion.svg) |
| **Código** | `backend/app/routers/punch_corrections.py` · `backend/app/services/punch_corrections.py` · UI `Inconsistencias.js` / `HoursPreview.js` |

## Secuencia del patrón

![Secuencia del Command](../../diagrams/plantuml/d_pseq_sup_006_command_correccion.svg)

El router arma el comando y llama a `execute(db)`; validar, mutar la fichada y registrar la auditoría ocurren juntos, y si falla algo se hace rollback.

## Alternativas, beneficios y costos

### Alternativas consideradas

| Alternativa | Por qué no |
|-------------|------------|
| Endpoints PATCH sobre la fichada con `if tipo == …` | Validación, mutación y auditoría quedan mezcladas y duplicadas entre Anomalías y Horas. |
| Funciones sueltas `set_checkout()` / `adjust()` | Sin interfaz común, la auditoría puede olvidarse al agregar un tipo nuevo. |
| Event sourcing de las fichadas | Excesivo para el alcance: solo hace falta auditar las correcciones. |

### Beneficios

- Validar + mutar + auditar siempre juntos, en una sola unidad.
- El mismo comando se dispara desde Anomalías y desde Editar día en Horas.
- Un nuevo tipo de corrección = un nuevo ConcreteCommand; la auditoría (`CorreccionFichada`, `anomaly_kind`) es uniforme.

### Costos

- Una clase por tipo de corrección.
- Hoy no hay deshacer (undo) aunque el patrón lo permitiría.
- Una indirección más que una función; hay que cuidar que cada comando nuevo registre la auditoría.
